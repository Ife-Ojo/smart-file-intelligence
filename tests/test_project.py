import tempfile
import unittest
from pathlib import Path

from smart_file_intelligence.analyzer import (
    find_files,
    count_extensions,
    find_largest_files,
)

from smart_file_intelligence.duplicates import (
    find_duplicates,
    calculate_duplicate_savings,
)


class TestSmartFileIntelligence(unittest.TestCase):

    def test_find_files(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)

            (folder / "file1.txt").write_text("hello")
            (folder / "file2.pdf").write_text("hello")

            files = find_files(folder)

            self.assertEqual(len(files), 2)

    def test_count_extensions(self):
        files = [
            Path("one.pdf"),
            Path("two.pdf"),
            Path("photo.jpg"),
        ]

        counts = count_extensions(files)

        self.assertEqual(counts[".pdf"], 2)
        self.assertEqual(counts[".jpg"], 1)

    def test_find_largest_files(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)

            small = folder / "small.txt"
            large = folder / "large.txt"

            small.write_text("small")
            large.write_text("this is a much larger file")

            files = [small, large]

            result = find_largest_files(files, limit=1)

            self.assertEqual(result[0][0], large)

    def test_find_duplicates(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)

            file1 = folder / "file1.txt"
            file2 = folder / "file2.txt"

            file1.write_text("same content")
            file2.write_text("same content")

            duplicates = find_duplicates([file1, file2])

            self.assertEqual(len(duplicates), 1)

    def test_duplicate_savings(self):
        with tempfile.TemporaryDirectory() as temp:
            folder = Path(temp)

            file1 = folder / "file1.txt"
            file2 = folder / "file2.txt"

            file1.write_text("same content")
            file2.write_text("same content")

            duplicates = find_duplicates([file1, file2])

            savings = calculate_duplicate_savings(duplicates)

            self.assertEqual(savings, file1.stat().st_size)


if __name__ == "__main__":
    unittest.main()
