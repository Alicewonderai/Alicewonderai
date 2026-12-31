import unittest
from main import calculate_split
class Tests(unittest.TestCase):
    def test_split(self):
        self.assertEqual(calculate_split(100, 10, 2), 55.0)
    def test_zero_people(self):
        with self.assertRaises(ValueError):
            calculate_split(50, 10, 0)
if __name__ == "__main__":
    unittest.main()
