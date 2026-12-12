"""Path rules for the summarized CSV. The heavy ML imports are stubbed; nothing is downloaded or loaded."""
import os
import sys
import unittest
from unittest.mock import MagicMock

for name in ("fitz", "pdfplumber", "spacy", "transformers", "tqdm", "pandas"):
    sys.modules.setdefault(name, MagicMock())
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from summarizer import summary_output_path  # noqa: E402


class SummaryOutputPathTests(unittest.TestCase):
    def test_lowercase_csv_gets_the_suffix(self):
        self.assertEqual(summary_output_path("data/reports.csv"), os.path.join("data", "reports_with_summaries.csv"))

    def test_uppercase_extension_is_not_the_input_path(self):
        # The folder scan accepts any case, so this used to overwrite the input file.
        self.assertNotEqual(summary_output_path("Reports.CSV"), "Reports.CSV")
        self.assertEqual(summary_output_path("Reports.CSV"), "Reports_with_summaries.csv")

    def test_only_the_final_extension_changes(self):
        self.assertEqual(summary_output_path("a.csv.csv"), "a.csv_with_summaries.csv")

    def test_folder_is_kept_even_if_it_contains_csv(self):
        path = os.path.join("runs.csv.d", "r.csv")
        self.assertEqual(summary_output_path(path), os.path.join("runs.csv.d", "r_with_summaries.csv"))


if __name__ == "__main__":
    unittest.main()
