import unittest
from commands import get_time, get_date

class TestCommands(unittest.TestCase):
    def test_get_time(self):
        time_str = get_time()
        self.assertIsInstance(time_str, str)
        self.assertIn(":", time_str)

    def test_get_date(self):
        date_str = get_date()
        self.assertIsInstance(date_str, str)
        self.assertIn("-", date_str)

if __name__ == "__main__":
    unittest.main()
