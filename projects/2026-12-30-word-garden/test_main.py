import unittest
from main import analyze_text
class Tests(unittest.TestCase):
    def test_word_counts(self):
        result = analyze_text("Rose rose Lily")
        self.assertEqual(result["words"], 3)
        self.assertEqual(result["unique_words"], 2)
    def test_empty_text(self):
        self.assertEqual(analyze_text("")["words"], 0)
if __name__ == "__main__":
    unittest.main()
