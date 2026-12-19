"""Read-only Annex camera fit. Unreal axes, cm, degrees, no roll."""
from itertools import product
from math import cos, sin, tan, radians, isfinite

PADS = tuple(f"HF_EmptyPad_{i}" for i in range(1, 6))
ROOT = "HF_RootMarker"
MAP = "/Game/HiveFall/HFUE001/Maps/L_HF_ResearchAnnex.L_HF_ResearchAnnex"


def corners(box):
    center, extent = box
    if (len(center) != 3 or len(extent) != 3 or
            not all(isfinite(x) for v in box for x in v) or min(extent) < 0):
        raise ValueError("Invalid world bounds")
    for signs in product((-1, 1), repeat=3):
        yield tuple(c + s * e for c, s, e in zip(center, signs, extent))


def envelope(points):
    axes = list(zip(*points))
    return (tuple((max(a)+min(a))/2 for a in axes),
            tuple((max(a)-min(a))/2 for a in axes))


def fit(boxes, aspect, yaw=0, pitch=-60, hfov=75, margin=.08):
    """Back away along the view axis until all corners fit inside each inset edge."""
    if (len(boxes) != 6 or not all(map(isfinite, (aspect, yaw, pitch, hfov, margin)))
            or aspect <= 0 or not -90 <= pitch < 0 or not 0 < hfov < 180
            or not 0 <= margin < .5):
        raise ValueError("Expected five pads, one HQ and a valid downward perspective")
    points = [p for box in boxes for p in corners(box)]
    focus, _ = envelope(points)
    y, p = radians(yaw), radians(pitch)
    forward = (cos(y)*cos(p), sin(y)*cos(p), sin(p))
    right = (-sin(y), cos(y), 0)
    up = (-cos(y)*sin(p), -sin(y)*sin(p), cos(p))
    slope = tan(radians(hfov)/2) * (1 - 2*margin)
    distance = 0.
    for point in points:
        def project(axis):
            return sum((x-c)*a for x, c, a in zip(point, focus, axis))
        depth = max(20., abs(project(right))/slope, abs(project(up))*aspect/slope)
        distance = max(distance, depth - project(forward))
    return tuple(x - distance*f for x, f in zip(focus, forward))


def landmark_boxes(actors):
    groups = {key: [] for key in (*PADS, ROOT)}
    extras = {key: [] for key in groups}
    for actor in actors:
        label = actor.get_actor_label(False)
        if label in groups:
            groups[label].append(actor)
        elif label == "HF_RootPlinth" or label.startswith("HF_RootRib_"):
            extras[ROOT].append(actor)
        else:
            for i, pad in enumerate(PADS, 1):
                if label.startswith(tuple(f"HF_Pad{k}_{i}_" for k in ("RailX","RailY","Corner"))):
                    extras[pad].append(actor)
    boxes = []
    for name, matches in groups.items():
        if len(matches) != 1:
            raise RuntimeError(f"Expected one {name}, found {len(matches)}")
        points = []
        for actor in matches + extras[name]:
            center, extent = actor.get_actor_bounds(False, True)
            if actor is matches[0] and (extent.x <= 0 or extent.y <= 0):
                raise RuntimeError(f"Missing horizontal bounds for {name}")
            points.extend(corners(((center.x, center.y, center.z), (extent.x, extent.y, extent.z))))
        boxes.append(envelope(points))
    return boxes


def editor_boxes():
    import unreal
    editor = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
    if editor.get_editor_world().get_path_name() != MAP:
        raise RuntimeError("Open the Research Annex first")
    actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    return landmark_boxes(actors.get_all_level_actors())


if __name__ == "__main__":
    import json
    bounds = editor_boxes()
    for width, height in ((16, 9), (16, 10), (4, 3)):
        print("HF_ANNEX_FIT", json.dumps(dict(aspect=[width, height],
              xyz_cm=fit(bounds, width/height), yaw=0, pitch=-60,
              horizontal_fov=75, margin=.08, scope="editor bounds only")))
