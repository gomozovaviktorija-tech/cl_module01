
import unittest
import tempfile
from pathlib import Path
from src.pipeline import tokenize, load_rows


class ExtraTests(unittest.TestCase):

    def test_invalid_csv_header(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "invalid.csv"
            path.write_text(
                "id,content\n1,Текст\n",
                encoding="utf-8"
            )
            with self.assertRaises(ValueError):
                load_rows(path)

    def test_compare_configurations(self):
        text = "Чат-бот и я"
        self.assertEqual(
            tokenize(text, keep_hyphenated=False,
                     min_token_length=1),
            ["чат", "бот", "и", "я"]
        )
        self.assertEqual(
            tokenize(text, keep_hyphenated=True,
                     min_token_length=2),
            ["чат-бот"]
        )

    def test_regression_multiple_hyphens(self):
        self.assertEqual(
            tokenize("мама-мыла-раму",
                     keep_hyphenated=False),
            ["мама", "мыла", "раму"]
        )
