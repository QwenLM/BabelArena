import io
import json
import sys
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from scripts import passk_report


class PassReportTests(unittest.TestCase):
    def test_truncated_trial_count_produces_valid_json(self):
        row = passk_report._row("tau3", "en", "example", {"one": [True, False]})
        out = io.StringIO()
        args = ["passk_report.py", "--run-id", "example", "--format", "json"]
        with patch.object(passk_report, "collect", return_value=([row], [], {})), \
                patch.object(sys, "argv", args), redirect_stdout(out):
            self.assertEqual(passk_report.main(), 0)

        result = json.loads(out.getvalue(), parse_constant=self.fail)["rows"][0]
        self.assertEqual(result["pass^1"], 0.5)
        self.assertIsNone(result["pass^3"])
        self.assertIn("--", passk_report.as_markdown([row], {}))
