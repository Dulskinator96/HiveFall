import unittest
from remote_check import accepted


class GateTests(unittest.TestCase):
    def setUp(self):
        self.result = unittest.TestResult()
        self.result.testsRun = 1

    def test_missing(self):
        self.assertFalse(accepted(self.result, {"a"}, ["b"]))
        self.assertFalse(accepted(self.result, set(), []))
        self.assertFalse(accepted(self.result, {"a"}, ["a", "a"]))

    def test_skip(self):
        self.result.skipped.append(("a", "fixture unavailable"))
        self.assertFalse(accepted(self.result, {"a"}, ["a"]))

    def test_failure(self):
        self.result.failures.append(("a", "deliberate"))
        self.assertFalse(accepted(self.result, {"a"}, ["a"]))

    def test_success(self):
        self.assertTrue(accepted(self.result, {"a"}, ["a"]))
