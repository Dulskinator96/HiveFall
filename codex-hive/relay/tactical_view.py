"""Executable reference for Blueprint input routing. No editor or pawn writes."""
from dataclasses import dataclass, replace
from math import radians, sin, cos, hypot, isfinite
from annex_camera import fit

KEYS = frozenset("WASD")


@dataclass(frozen=True)
class View:
    pawn: str
    orbit: tuple = (0., -15., 400.)  # third-person yaw, pitch, boom cm
    tactical: bool = False
    eye: tuple = ()
    yaw: float = 0.
    pitch: float = -60.
    held: frozenset = frozenset()
    blocked: frozenset = frozenset()


def step(view, held, dt, boxes, aspect, pan_speed=1200.):
    """Return camera state and unit movement intent. TOGGLE is a logical action."""
    if not all(isfinite(v) and v >= 0 for v in (dt, pan_speed)):
        raise ValueError("Invalid frame time or speed")
    held = frozenset(held)
    toggle = "TOGGLE" in held - view.held
    blocked = (KEYS if toggle else view.blocked) & held
    view = replace(view, held=held, blocked=blocked, tactical=view.tactical ^ toggle)
    keys = held - blocked
    x = ("W" in keys) - ("S" in keys)
    y = ("D" in keys) - ("A" in keys)
    scale = max(1., hypot(x,y))
    if not view.tactical:
        return view, (x/scale, y/scale)
    eye = view.eye or fit(boxes, aspect, view.yaw, view.pitch)
    a = radians(view.yaw)
    d = dt * pan_speed / scale
    eye = (eye[0]+d*(x*cos(a)-y*sin(a)), eye[1]+d*(x*sin(a)+y*cos(a)), eye[2])
    return replace(view, eye=eye), (0.,0.)
