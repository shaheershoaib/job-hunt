import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


PLUGIN = Path(__file__).resolve().parents[1]
SCRIPT = PLUGIN / "skills/job-hunt/scripts/tracker.py"


class TrackerTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.tracker = Path(directory.name) / "tracker.csv"

    def cli(self, *args, code=0):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--file", str(self.tracker), *args],
            capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, code, result.stderr)
        return json.loads(result.stdout) if result.stdout else None

    def add_job(self, title="Operations Analyst", company="Example Works", *options, code=0):
        return self.cli("add", *options, f"company={company}", f"title={title}",
                        "location=Remote", code=code)

    def test_dedupe_by_normalized_title_company_and_location(self):
        first = self.add_job()
        duplicate = self.add_job(" OPERATIONS  analyst ", "example works", code=3)
        self.assertEqual(first, duplicate)
        self.assertEqual(self.cli("list"), [first])

    def test_dedupe_prefers_requisition_and_keeps_distinct_requisitions(self):
        first = self.add_job("Operations Analyst", "Example Works", "--req-id", "DEMO/41")
        duplicate = self.add_job("Renamed Role", "example works", "--req-id", "DEMO/41", code=3)
        second = self.add_job("Operations Analyst", "Example Works", "--req-id", "DEMO/42")
        third = self.add_job("Renamed Role", "Other Employer", "--req-id", "DEMO/41")
        self.assertEqual(first, duplicate)
        self.assertEqual(len({first["id"], second["id"], third["id"]}), 3)
        self.assertEqual(self.cli("find", "--company", "Example Works", "--req-id", "DEMO/41"), first)

    def test_falls_back_when_only_one_requisition_is_known(self):
        first = self.add_job("Operations Analyst", "Example Works", "--req-id", "DEMO-41")
        self.assertEqual(self.add_job(code=3), first)
        self.assertEqual(self.cli("find", "--company", "example works", "--title",
                                  "operations analyst", "--location", "remote"), first)

    def test_status_update_updates_dates_and_persists_exact_csv_columns(self):
        row = self.add_job()
        ready = self.cli("update", row["id"], "status=Ready to submit", "next_step=User review")
        self.assertTrue(ready["date_ready"])
        self.assertFalse(ready["date_applied"])
        self.assertEqual(self.cli("list", "--status", "Ready to submit"), [ready])
        applied = self.cli("update", row["id"], "status=Applied", "date_applied=2026-01-12",
                           "next_step=")
        self.assertEqual(applied["date_applied"], "2026-01-12")
        self.assertEqual(applied["date_ready"], ready["date_ready"])
        self.assertEqual(applied["status"], "Applied")
        self.assertEqual(self.cli("list", "--status", "Ready to submit"), [])
        with self.tracker.open(newline="", encoding="utf-8") as stream:
            reader = csv.DictReader(stream)
            self.assertEqual(reader.fieldnames, [
                "id", "date_found", "company", "title", "location", "work_mode", "url",
                "source", "ats", "match_score", "status", "date_ready", "date_applied",
                "resume_file", "folder", "next_step", "last_update", "notes", "notion_page_id",
            ])
            self.assertEqual(list(reader), [applied])

    def test_unknown_submission_date_stays_blank_after_tracking_updates(self):
        row = self.add_job()
        applied = self.cli("update", row["id"], "status=Applied", "date_applied=")
        latest = self.cli("update", row["id"], "next_step=Review employer reply")
        self.assertEqual(applied["date_applied"], "")
        self.assertEqual(latest["date_applied"], "")
