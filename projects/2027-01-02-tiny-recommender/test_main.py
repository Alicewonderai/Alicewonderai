import unittest
from main import recommend
class Tests(unittest.TestCase):
    def test_ranks_matches(self):
        result = recommend({"tea", "cats"}, {"A": {"tea"}, "B": {"tea", "cats"}})
        self.assertEqual(result[0], ("B", 2))
if __name__ == "__main__":
    unittest.main()
