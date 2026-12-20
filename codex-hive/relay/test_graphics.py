"""CPU visibility probe. Cast perspective rays against synthetic landmark bounds."""
from math import radians, tan, cos, sin
import unittest
from annex_camera import fit
from test_annex_camera import CENTERS

BOXES = [(c, (215, 215, 12) if i < 5 else (145, 145, 150))
         for i, c in enumerate(CENTERS)]


def visibility(boxes, eye, yaw, width, height):
    # Invert projection at pixel centers. Unreal Z is up. Fixed 75 HFOV, -60 pitch.
    scale = 2*tan(radians(37.5))/width
    cy, sy = cos(radians(yaw)), sin(radians(yaw))
    cp, sp = cos(radians(-60)), sin(radians(-60))
    hits = [0] * len(boxes)
    bounds = [[(p-o-e, p-o+e) for p,o,e in zip(c, eye, ext)] for c,ext in boxes]
    for row in range(height):
        v = (height/2-row-.5)*scale
        for col in range(width):
            u = (col+.5-width/2)*scale
            ray = ((cp-v*sp)*cy-u*sy, (cp-v*sp)*sy+u*cy, sp+v*cp)
            winner, closest = None, float("inf")
            for i, box in enumerate(bounds):
                near, far = 0., closest
                for (lo, hi), d in zip(box, ray):
                    if abs(d) < 1e-12:
                        if not lo <= 0 <= hi:
                            break
                        continue
                    a,b = lo/d, hi/d
                    near, far = max(near,min(a,b)), min(far,max(a,b))
                    if far <= near:
                        break
                else:
                    closest, winner = near, i
            if winner is not None:
                hits[winner] += 1
    return hits


class GraphicsTests(unittest.TestCase):
    def test_visible(self):
        counts = []
        for w,h in [(128,72),(128,80),(128,96),(72,128)]:
            for yaw in (0,45,90,180):
                eye = fit(BOXES,w/h,yaw)
                hits = visibility(BOXES,eye,yaw,w,h)
                self.assertEqual(len(hits), 6)
                self.assertGreaterEqual(min(hits), 4, (w,h,yaw,hits))
                counts.append(min(hits))
        print("Visibility: 16 synthetic frames, minimum landmark pixels",min(counts))

    def test_occluded(self):
        eye = fit(BOXES,16/9)
        cover = ((0,0,600),(10000,10000,10))
        hits = visibility(BOXES+[cover],eye,0,128,72)
        self.assertEqual(hits[:6], [0]*6)
        self.assertGreater(hits[-1],0)

    def test_depth(self):
        eye = fit(BOXES,16/9)
        self.assertEqual(visibility(BOXES,eye,0,128,72),
                         visibility(BOXES[::-1],eye,0,128,72)[::-1])
