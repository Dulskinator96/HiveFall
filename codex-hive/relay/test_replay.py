"""Exercise input transitions over time without requiring the game engine."""
from dataclasses import replace
from math import hypot
import unittest
from annex_camera import fit
from tactical_view import step, View
from test_annex_camera import CENTERS

BOXES = [(center,(200,200,15)) for center in CENTERS]


def tick(state, keys=(), dt=1/60, aspect=16/9):
    return step(state,keys,dt,BOXES,aspect)


class ReplayTests(unittest.TestCase):
    def test_rates(self):
        for rate in (24,30,60,90,120,144):
            state,_ = tick(View("Warrior",yaw=90),["TOGGLE"])
            x,y,z = state.eye
            for _ in range(rate):
                state,intent = tick(state,"WD",1/rate)
                self.assertEqual(intent,(0,0))
            dx,dy = state.eye[0]-x,state.eye[1]-y
            self.assertAlmostEqual(hypot(dx,dy),1200)
            self.assertAlmostEqual(dx,-dy)
            self.assertLess(dx,0)
            self.assertEqual(z,state.eye[2])
        print("One-second diagonal pan at six update rates: 1200 cm")

    def test_handoff(self):
        initial = state = View("Warrior",orbit=(70,-25,420))
        for i in range(100):
            key = "WASD"[i%4]
            state,move = tick(state,[key])
            self.assertNotEqual(move,(0,0))
            for expected in (True,False):
                state,_ = tick(state,[key,"TOGGLE"])
                self.assertEqual(state.tactical, expected)
                held,move = tick(state,[key,"TOGGLE"])
                self.assertEqual(held,state)
                self.assertEqual(move,(0,0))
                state,move = tick(held,[key])
                self.assertEqual(state.eye,held.eye)
                self.assertEqual(move,(0,0))
            state,_ = tick(state)
            self.assertEqual((state.pawn,state.orbit),(initial.pawn,initial.orbit))

    def test_resize(self):
        state,_ = tick(View("Warrior"),["TOGGLE"])
        state,_ = tick(state,"D")
        old = state.eye
        # Explicit reframe per the existing reference contract.
        state,move = tick(replace(state,eye=()),aspect=9/16)
        self.assertEqual(state.eye,fit(BOXES,9/16))
        self.assertNotEqual(old,state.eye)
        self.assertEqual(move,(0,0))
