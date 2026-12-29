"""Run with python3 -m unittest. The browser's additional override has its own tests."""
import json
import unittest

from reproduce import CASES, evaluate


class RoutingPolicyTests(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads(CASES.read_text(encoding="utf-8"))
        self.ticket = self.rows[0]

    def test_accuracy_can_hide_an_urgent_miss(self):
        self.assertEqual(len(self.rows), 20)
        for threshold, count, correct in [(.9, 9, 7), (.95, 4, 4)]:
            self.assertEqual(evaluate(self.rows, threshold), {
                "automated": count, "correct": correct, "missed": ["T18"]
            })

    def test_threshold_includes_equality(self):
        row = dict(self.ticket, confidence=.9)
        self.assertEqual(evaluate([row], .9)["automated"], 1)
        self.assertEqual(evaluate([row], .91)["automated"], 0)

    def test_flag_overrides_high_confidence(self):
        row = dict(self.ticket, urgent_flag=True, confidence=1)
        self.assertEqual(evaluate([row], 1)["automated"], 0)

    def test_ground_truth_does_not_change_selection(self):
        row = dict(self.ticket, urgent=True, expected_queue="Unknown")
        self.assertEqual(evaluate([row], .9), {
            "automated": 1, "correct": 0, "missed": [row["id"]]
        })

    def test_invalid_inputs(self):
        for value in [-.01, 1.01, float("nan"), True, "0.7"]:
            with self.assertRaises(ValueError):
                evaluate(self.rows, value)
            with self.assertRaises(ValueError):
                evaluate([dict(self.ticket, confidence=value)], .9)
        for rows in [[], [self.ticket] * 2, [dict(self.ticket, urgent_flag="false")]]:
            with self.assertRaises(ValueError):
                evaluate(rows, .9)
