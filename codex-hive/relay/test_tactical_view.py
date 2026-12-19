import unittest
from math import hypot, radians, sin, cos
from tactical_view import View, step
from test_annex_camera import CENTERS
from annex_camera import fit

BOXES = [(c,(200,200,15)) for c in CENTERS]


def tick(v, *keys):
    return step(v, keys, 1/60, BOXES, 16/9)


class RoutingTests(unittest.TestCase):
    def test_directions(self):
        for yaw in range(360):
            v = View("Warrior", orbit=(yaw,-20,350), yaw=yaw)
            t, _ = tick(v, "TOGGLE")
            a = radians(yaw)
            for key, (x,y) in zip("WASD", [(1,0),(0,-1),(-1,0),(0,1)]):
                self.assertEqual(tick(v,key)[1], (x,y))
                p, move = tick(t,key)
                self.assertEqual(move, (0,0))
                self.assertAlmostEqual(p.eye[0]-t.eye[0], 20*(x*cos(a)-y*sin(a)))
                self.assertAlmostEqual(p.eye[1]-t.eye[1], 20*(x*sin(a)+y*cos(a)))

    def test_reversible(self):
        v = View("Warrior", orbit=(99,-30,500))
        t, _ = tick(v,"W","TOGGLE")
        self.assertEqual(t.eye, fit(BOXES,16/9))
        self.assertEqual(tick(t,"W","TOGGLE")[0], t)
        p, _ = tick(tick(t)[0],"W","D")
        self.assertAlmostEqual(hypot(p.eye[0]-t.eye[0],p.eye[1]-t.eye[1]),20)
        back, move = tick(p,"TOGGLE","D")
        self.assertEqual((back.pawn,back.orbit,back.tactical,move),(v.pawn,v.orbit,False,(0,0)))
        self.assertEqual(tick(back,"D")[1],(0,0))
        self.assertEqual(tick(tick(back)[0],"TOGGLE")[0].eye,p.eye)

    def test_conflicting_inputs(self):
        v = View("Warrior")
        self.assertEqual(tick(v,*"WASD")[1],(0,0))
        self.assertAlmostEqual(hypot(*tick(v,"W","D")[1]),1)
        with self.assertRaises(ValueError):
            step(v,[],float("nan"),BOXES,1)
