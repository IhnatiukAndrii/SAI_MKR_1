import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("check_overview.py")
SAMPLE = Path(__file__).resolve().parents[2] / "evidence" / "profile-2026-11-30" / "overview.txt"
OLD_TITLE = "Next.js Supabase SaaS developer Full Stack Developer MVP development"


def reorder_paragraphs(text: str) -> str:
    paragraphs = text.split("\n\n")
    paragraphs[3], paragraphs[4] = paragraphs[4], paragraphs[3]
    return "\n\n".join(paragraphs).replace("30.11.26", "01.12.26")


class CheckOverviewTest(unittest.TestCase):
    def setUp(self) -> None:
        self.original = SAMPLE.read_text(encoding="utf-8")
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def run_check(self, new_text: str, *extra: str) -> subprocess.CompletedProcess[str]:
        new_file = Path(self.tmp.name) / "new.txt"
        new_file.write_text(new_text, encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(SCRIPT), str(SAMPLE), str(new_file), *extra],
            capture_output=True,
            text=True,
        )

    def test_reorder_with_new_date_passes(self) -> None:
        result = self.run_check(
            reorder_paragraphs(self.original),
            "--old-title", OLD_TITLE,
            "--new-title", "Supabase Next.js MVP development SaaS developer Full Stack Developer",
        )
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_added_word_fails(self) -> None:
        result = self.run_check(reorder_paragraphs(self.original).replace("I ship.", "I always ship."))
        self.assertEqual(result.returncode, 1)
        self.assertIn("always", result.stdout)

    def test_removed_keyword_fails(self) -> None:
        result = self.run_check(reorder_paragraphs(self.original).replace("Supabase is my core backend", "It is my core backend"))
        self.assertEqual(result.returncode, 1)
        self.assertIn("words removed", result.stdout)

    def test_unchanged_text_fails(self) -> None:
        result = self.run_check(self.original)
        self.assertEqual(result.returncode, 1)
        self.assertIn("unchanged", result.stdout)

    def test_title_with_new_keyword_fails(self) -> None:
        result = self.run_check(
            reorder_paragraphs(self.original),
            "--old-title", OLD_TITLE,
            "--new-title", "Supabase Next.js MVP development SaaS developer Stripe Developer",
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("title", result.stdout)

    def test_overview_over_limit_fails(self) -> None:
        result = self.run_check(reorder_paragraphs(self.original) + " " * 10)
        self.assertEqual(result.returncode, 1)
        self.assertIn("> 5000", result.stdout)


if __name__ == "__main__":
    unittest.main()
