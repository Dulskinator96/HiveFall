"""Independent inverse-rotation projection. Editor actors are test doubles."""
import unittest
from types import SimpleNamespace
from math import radians, sin, cos, tan
from annex_camera import fit, corners, landmark_boxes, PADS, ROOT

# December 8 PIE centers. Extents below are synthetic stress cases.
CENTERS = [(-1450,-1250,5),(-600,-1250,5),(1600,-1350,5),
           (-950,1300,5),(100,1300,5),(1660,1300,150)]


def actor(name, x=0):
    return SimpleNamespace(get_actor_label=lambda _: name,
        get_actor_bounds=lambda *_: (SimpleNamespace(x=x,y=0,z=0), SimpleNamespace(x=1,y=1,z=1)))


class CameraTests(unittest.TestCase):
    def test_frustum(self):
        for extent in [(0,0,0), (250,250,15), (145,80,330)]:
            boxes = [(c, extent) for c in CENTERS]
            for aspect in (16/9, 16/10, 4/3, 2742/782):
                for yaw in range(0, 360, 15):
                    for pitch in (-90, -60, -30):
                        eye = fit(boxes, aspect, yaw, pitch)
                        y, p = radians(yaw), radians(pitch)
                        for box in boxes:
                            for point in corners(box):
                                x, b, z = (v-e for v,e in zip(point, eye))
                                x, b = x*cos(y)+b*sin(y), b*cos(y)-x*sin(y)
                                depth, h = x*cos(p)+z*sin(p), z*cos(p)-x*sin(p)
                                self.assertGreaterEqual(depth, 20-1e-8)
                                half = depth*tan(radians(37.5))
                                self.assertLessEqual(max(abs(b), abs(h)*aspect)/half, .84000001)

    def test_groups(self):
        actors = [actor(name) for name in (*PADS, ROOT)]
        for bad in (actors[:-1], actors+[actors[0]]):
            with self.assertRaises(RuntimeError):
                landmark_boxes(bad)
        boxes = landmark_boxes(actors+[actor("HF_PadRailX_2_-1",10),
                                actor("HF_RootRib_0",20), actor("Other",999)])
        self.assertEqual([b[1][0] for b in boxes], [1,6,1,1,1,11])

    def test_bad_inputs(self):
        boxes = [(c,(0,0,0)) for c in CENTERS]
        for arg in [dict(aspect=0), dict(aspect=float("nan")), dict(pitch=1),
                    dict(margin=.5), dict(hfov=180)]:
            with self.assertRaises(ValueError):
                fit(boxes, **{"aspect": 1, **arg})
        for bad in [boxes[:-1], boxes+[boxes[0]], boxes[:-1]+[((0,0,0),(-1,1,1))]]:
            with self.assertRaises(ValueError):
                fit(bad, 1)
