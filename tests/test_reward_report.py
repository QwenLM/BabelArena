import json
import tempfile
import unittest
from pathlib import Path

from scripts import passk_report, report


class RewardReportTests(unittest.TestCase):
    def test_exclude_infrastructure_failures_but_keep_scored_zeroes(self):
        simulations = [
            {"task_id": "a", "reward_info": {"reward": 1}},
            {"task_id": "b", "reward_info": {"reward": 0}},
            {"task_id": "c", "termination_reason": "infrastructure_error",
             "reward_info": {"reward": 0}},
            {"task_id": "d", "reward_info": {"reward": 0, "info": {"evaluation_error": "failed"}}},
        ]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "results.json"
            path.write_text(json.dumps({"simulations": simulations}), encoding="utf-8")
            summary = report._reward_rows(path)
            self.assertEqual(passk_report._bits_tau_like(path), {"a": [True], "b": [False]})
            self.assertEqual(summary["score"], 0.5)
            self.assertEqual(summary["n"], 2)
            self.assertEqual(summary["unscored"], 2)

            path.write_text(json.dumps({"simulations": simulations[2:]}), encoding="utf-8")
            self.assertIsNone(report._reward_rows(path))
