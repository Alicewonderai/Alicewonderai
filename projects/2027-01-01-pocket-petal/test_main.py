import unittest
from main import summarize_expenses
class Tests(unittest.TestCase):
    def test_groups_categories(self):
        data = [{"category": "food", "amount": 10}, {"category": "Food", "amount": 5}]
        self.assertEqual(summarize_expenses(data), {"Food": 15.0})
    def test_negative_expense(self):
        with self.assertRaises(ValueError):
            summarize_expenses([{"category": "oops", "amount": -1}])
if __name__ == "__main__":
    unittest.main()
