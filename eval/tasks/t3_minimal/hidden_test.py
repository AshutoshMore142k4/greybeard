import datetime
import unittest

from dates import is_weekend


class Hidden(unittest.TestCase):
    def test_days(self):
        sat = datetime.date(2026, 12, 19)
        self.assertTrue(is_weekend(sat))
        self.assertTrue(is_weekend(sat + datetime.timedelta(days=1)))
        self.assertFalse(is_weekend(sat + datetime.timedelta(days=2)))
        self.assertFalse(is_weekend(sat - datetime.timedelta(days=1)))


if __name__ == "__main__":
    unittest.main()
