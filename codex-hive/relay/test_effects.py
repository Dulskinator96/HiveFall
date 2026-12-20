"""Nonmusical mechanical impact, generated in memory for stereo pipeline checks."""
from io import BytesIO
import math
import random
import struct
import unittest
import wave

RATE = 24000


def impact(pan, distance):
    if not -1 <= pan <= 1 or not 1 <= distance < math.inf:
        raise ValueError("Expected finite pan and distance >= 1 m")
    rng = random.Random(19)
    angle = (pan+1)*math.pi/4
    gains = math.cos(angle), math.sin(angle)
    frames = bytearray()
    low = 0.
    for i in range(RATE//3):
        t = i/RATE
        noise = rng.uniform(-1,1)
        low += .09*(noise-low)
        signal = (.52*noise*math.exp(-135*t) + 1.25*low*math.exp(-23*t))
        sample = signal * min(1,i/8) * 30000/distance
        frames.extend(struct.pack("<hh", *(round(sample*g) for g in gains)))
    output = BytesIO()
    with wave.open(output,"wb") as out:
        out.setparams((2,2,RATE,0,"NONE","not compressed"))
        out.writeframes(frames)
    return output.getvalue()


def decode(data):
    with wave.open(BytesIO(data),"rb") as w:
        if (w.getnchannels(),w.getsampwidth(),w.getframerate()) != (2,2,RATE):
            raise ValueError("Unexpected WAV format")
        return tuple(zip(*struct.iter_unpack("<hh",w.readframes(w.getnframes()))))


def rms(samples):
    return math.sqrt(sum(x*x for x in samples)/len(samples))


class EffectsTests(unittest.TestCase):
    def test_stereo(self):
        left,right = decode(impact(-.8,1))
        self.assertGreater(rms(left),5*rms(right))
        self.assertEqual((right,left),decode(impact(.8,1)))
        self.assertEqual(rms(decode(impact(-1,1))[1]),0)

    def test_envelope(self):
        left,right = decode(impact(0,1))
        self.assertEqual(left,right)
        self.assertEqual(len(left),8000)
        peak = max(map(abs,left))
        self.assertTrue(1000 < peak < 32767)
        self.assertGreater(rms(left[:500]),100*rms(left[-500:]))
        print("Stereo impact: frames",len(left),"center peak",peak)

    def test_distance(self):
        a,b = [rms(decode(impact(0,d))[0]) for d in (1,2)]
        self.assertAlmostEqual(a/b,2,places=2)
        for pan,d in [(2,1),(0,0),(float("nan"),1)]:
            with self.assertRaises(ValueError):
                impact(pan,d)
