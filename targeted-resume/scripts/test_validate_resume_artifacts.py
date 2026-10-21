"""Regression checks using synthetic PDFs; no applicant data or CV regeneration.

Run in an approved PyMuPDF environment; set TMP/TEMP to the permitted scratch
directory when the workspace constrains temporary-file locations.
"""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pymupdf

import validate_resume_artifacts as validator


class ArtifactChecks(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.path = Path(self.scratch.name) / "synthetic.pdf"

    def pdf(self, bottoms=(760,), font=10, footer=False):
        with pymupdf.open() as doc:
            for index, bottom in enumerate(bottoms):
                page = doc.new_page(width=595, height=842)
                for y in range(70, bottom + 1, 14):
                    page.insert_text((48, y), "Synthetic research evidence for layout verification.", fontsize=font)
                if footer:
                    page.insert_text((290, 825), str(index + 1), fontsize=8)
            doc.save(self.path)
        return self.path

    def check(self, *args):
        output, errors = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors):
            code = validator.main([str(self.path), *args])
        return code, output.getvalue() + errors.getvalue()

    def test_one_page_company_passes(self):
        self.pdf()
        code, report = self.check("--layout", "required", "--require", "Synthetic")
        self.assertEqual(code, 0)
        self.assertIn("AUTOMATED_CHECKS_PASS", report)
        self.assertIn("VISUAL_REVIEW=REQUIRED_SEPARATELY", report)

    def test_two_pages_route_and_explicit_override(self):
        self.pdf((760, 700))
        self.assertEqual(self.check()[0], 1)
        self.assertEqual(self.check("--purpose", "research")[0], 0)
        self.assertEqual(self.check("--max-pages", "2")[0], 0)
        self.assertEqual(self.check("--purpose", "research", "--max-pages", "1")[0], 1)

    def test_footer_cannot_hide_nonfinal_gap(self):
        self.pdf((450, 730), footer=True)
        metrics, findings = validator.inspect_layout(self.path)
        self.assertLess(metrics[0]["body_bottom"], 470)
        self.assertGreater(metrics[0]["gap_ratio"], 0.4)
        self.assertTrue(any("NONFINAL_BOTTOM_GAP" in item for item in findings))

    def test_last_page_has_more_whitespace_tolerance(self):
        self.pdf((760, 580))
        self.assertEqual(self.check("--purpose", "research")[0], 0)
        self.pdf((580, 760))
        self.assertIn("NONFINAL_BOTTOM_GAP", self.check("--purpose", "research")[1])

    def test_very_sparse_final_page_needs_review(self):
        self.pdf((760, 400))
        code, report = self.check("--purpose", "research")
        self.assertEqual(code, 1)
        self.assertIn("FINAL_PAGE_BOTTOM_GAP", report)
        self.assertNotIn("FAIL=", report)

    def test_small_body_font_needs_review(self):
        self.pdf(font=8.8)
        code, report = self.check()
        self.assertEqual(code, 1)
        self.assertIn("SMALL_BODY_TEXT", report)

    def test_footer_only_page_needs_review(self):
        self.pdf((760, 0), footer=True)
        code, report = self.check("--purpose", "research")
        self.assertEqual(code, 1)
        self.assertIn("NO_BODY_TEXT", report)

    def test_legacy_text_and_size_constraints(self):
        self.pdf()
        code, report = self.check("--forbid", "Synthetic", "--require", "Absent", "--max-bytes", "10")
        self.assertEqual(code, 1)
        self.assertIn("required text missing", report)
        self.assertIn("forbidden text present", report)
        self.assertIn("limit is 10", report)

    def test_missing_layout_backend_never_claims_full_pass(self):
        self.pdf()
        with patch.object(validator, "inspect_layout", side_effect=ImportError):
            self.assertEqual(self.check("--layout", "required")[0], 2)
            code, report = self.check("--layout", "auto")
            self.assertEqual(code, 1)
            self.assertIn("LAYOUT_UNAVAILABLE", report)
            code, report = self.check("--layout", "skip")
            self.assertEqual(code, 0)
            self.assertIn("TEXT_CHECKS_PASS_LAYOUT_SKIPPED", report)

    def test_long_research_record_requires_explicit_length_decision(self):
        self.pdf((760, 760, 720))
        self.assertIn("RESEARCH_LENGTH", self.check("--purpose", "research")[1])
        self.assertEqual(self.check("--purpose", "research", "--max-pages", "3")[0], 0)

    def test_invalid_geometry_is_error(self):
        self.pdf()
        self.assertEqual(self.check("--header-band", "500", "--footer-band", "500")[0], 2)


if __name__ == "__main__":
    unittest.main()
