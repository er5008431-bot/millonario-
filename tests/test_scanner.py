import tempfile
import unittest
from pathlib import Path

from devkit.scanner import find_large_files, find_markers, project_summary


class ScannerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        (self.root / "main.py").write_text("# TODO: add feature\\nprint('hello')\\n", encoding="utf-8")
        (self.root / "notes.md").write_text("Remember to review this.\\n", encoding="utf-8")
        (self.root / ".git").mkdir()
        (self.root / ".git" / "ignored.txt").write_text("TODO ignored\\n", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def test_summary_counts_project_files_and_skips_git(self):
        result = project_summary(self.root)
        self.assertEqual(result["files"], 2)
        self.assertEqual(result["extensions"][".py"], 1)

    def test_marker_scan_finds_todo(self):
        result = find_markers(self.root)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["markers"], ["TODO"])

    def test_large_file_threshold(self):
        large = self.root / "large.bin"
        large.write_bytes(b"x" * 32)
        result = find_large_files(self.root, 16)
        self.assertEqual(result[0][0].name, "large.bin")


if __name__ == "__main__":
    unittest.main()
