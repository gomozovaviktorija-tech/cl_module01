
import unittest
from src.pipeline import tokenize, analyse_text


class OwnTokenizerTests(unittest.TestCase):

    def test_digits_only(self):
        self.assertEqual(tokenize("2026 123"), [])

    def test_yo_and_e(self):
        self.assertEqual(tokenize("Ёж еж"), ["ёж", "еж"])

    def test_mixed_alphabet(self):
        self.assertEqual(
            tokenize("ABCРусский"),
            ["abcрусский"]
        )

    def test_whitespace(self):
        self.assertEqual(
            tokenize("  слово\tи\nтекст  "),
            ["слово", "и", "текст"]
        )

    def test_multiple_hyphens(self):
        self.assertEqual(
            tokenize("мама-мыла-раму", keep_hyphenated=True),
            ["мама-мыла-раму"]
        )

    def test_long_dash(self):
        self.assertEqual(
            tokenize("Москва—Рига", keep_hyphenated=True),
            ["москва", "рига"]
        )

    def test_original_char_count(self):
        self.assertEqual(
            analyse_text("  кот  ")["char_count"],
            7
        )


if __name__ == "__main__":
    unittest.main()
