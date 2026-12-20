"""Fixed Python reference suites. No network, model, editor or account access."""
import argparse
import json
import os
import time
import unittest

SUITES = {
    "graphics": ("test_graphics", "GraphicsTests", ("visible", "occluded", "depth")),
    "effects": ("test_effects", "EffectsTests", ("stereo", "envelope", "distance")),
    "replay": ("test_replay", "ReplayTests", ("rates", "handoff", "resize")),
    "camera": ("test_annex_camera", "CameraTests", ("frustum", "groups", "bad_inputs")),
    "controls": ("test_tactical_view", "RoutingTests", ("directions", "reversible", "conflicting_inputs")),
    "examiner": ("test_remote_check", "GateTests", ("missing", "skip", "failure", "success")),
}


def flatten(suite):
    for case in suite:
        if isinstance(case, unittest.TestSuite):
            yield from flatten(case)
        else:
            yield case.id()


def accepted(result, expected, found):
    return bool(expected and expected <= set(found) and len(found) == len(set(found))
                and result.testsRun == len(found) and result.wasSuccessful()
                and not result.skipped and not result.expectedFailures)


def run(name):
    start = time.monotonic()
    module, cls, checks = SUITES[name]
    expected = {f"{module}.{cls}.test_{c}" for c in checks}
    suite = unittest.defaultTestLoader.loadTestsFromName(module)
    found = list(flatten(suite))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    passed = accepted(result, expected, found)
    receipt = dict(scope="python-reference", suite=name, revision=os.getenv("GITHUB_SHA", "local"),
                   tests=result.testsRun, failures=len(result.failures), errors=len(result.errors),
                   skipped=len(result.skipped), missing=sorted(expected-set(found)),
                   expected_failures=len(result.expectedFailures), passed=passed,
                   seconds=round(time.monotonic()-start, 4))
    print(json.dumps(receipt, sort_keys=True))
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
            summary.write("### Annex reference checks\n\n```json\n" +
                          json.dumps(receipt, indent=2) + "\n```\nNo Unreal session or visual acceptance.\n")
    return 0 if passed else 1


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("suite", choices=SUITES)
    raise SystemExit(run(parser.parse_args().suite))
