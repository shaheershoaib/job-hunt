import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from docx import Document
from docx.oxml.ns import qn


PLUGIN = Path(__file__).resolve().parents[1]
SCRIPT = PLUGIN / "skills/job-hunt/scripts/render_resume.py"


class RenderResumeTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.facts = self.root / "facts.json"
        self.facts.write_text(json.dumps([{"id": "F001", "text": "Mapped a workflow."}]))
        self.bullet = {"text": "Mapped a workflow.", "fact": "F001"}
        self.section = {"name": "Experience", "entries": [{"bullets": [self.bullet]}]}
        self.resume = {
            "first_name": "Alex", "last_name": "Example", "company": "Example Works",
            "contact": ["candidate@example.test"], "sections": [self.section],
        }
        self.output = self.root / "output"

    def render(self):
        resume_file = self.root / "resume.json"
        resume_file.write_text(json.dumps(self.resume), encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(resume_file), str(self.facts), str(self.output)],
            env={**os.environ, "PATH": ""}, capture_output=True, text=True, check=False,
        )

    def test_missing_fact_id_refused(self):
        del self.bullet["fact"]
        result = self.render()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Experience, entry 1, bullet 1", result.stderr)
        self.assertIn("missing fact ID", result.stderr)
        self.assertFalse(self.output.exists())

    def test_unknown_fact_id_refused(self):
        self.bullet["fact"] = "F999"
        result = self.render()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Experience, entry 1, bullet 1", result.stderr)
        self.assertIn("unknown fact ID 'F999'", result.stderr)
        self.assertFalse(self.output.exists())

    def test_summary_profile_and_objective_refused(self):
        for name in ("Summary", "Professional Summary", "Profile", "Career Objective"):
            with self.subTest(name=name):
                self.section["name"] = name
                result = self.render()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(f"section {name!r} is not allowed", result.stderr)
                self.assertFalse(self.output.exists())

    def test_docx_uses_body_contact_and_has_no_tables(self):
        result = self.render()
        self.assertEqual(result.returncode, 0, result.stderr)
        path = self.output / "Alex_Example_Resume_Example_Works.docx"
        self.assertEqual(result.stdout.splitlines()[0], str(path))
        document = Document(path)
        self.assertFalse(document.tables)
        self.assertEqual(document.styles["Normal"].font.name, "Arial")
        paragraphs = [paragraph.text for paragraph in document.paragraphs]
        self.assertIn("candidate@example.test", paragraphs)
        self.assertIn("Mapped a workflow.", paragraphs)
        self.assertNotIn("F001", "\n".join(paragraphs))
        self.assertFalse(document.sections[0].header.paragraphs[0].text)
        bullet_fonts = document.part.numbering_part.element.xpath(
            ".//w:lvl[w:numFmt[@w:val='bullet']]/w:rPr/w:rFonts",
        )
        self.assertTrue(bullet_fonts)
        self.assertEqual({font.get(qn("w:ascii")) for font in bullet_fonts}, {"Arial"})

    def test_filename_fields_cannot_escape_output_directory(self):
        self.resume["company"] = "../../Example Works"
        result = self.render()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(Path(result.stdout.splitlines()[0]).parent, self.output)
