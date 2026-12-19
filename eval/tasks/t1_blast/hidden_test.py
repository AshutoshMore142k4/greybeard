import unittest

from cart import cart_total
from inventory import restock
from util import parse_qty


class Hidden(unittest.TestCase):
    def test_cart_empty(self):
        self.assertEqual(cart_total([("", 5), ("2", 3)]), 6)

    def test_inventory_empty(self):
        self.assertEqual(restock(10, ""), 10)

    def test_whitespace(self):
        self.assertEqual(parse_qty(" 3 "), 3)

    def test_garbage_still_raises(self):
        with self.assertRaises(ValueError):
            parse_qty("abc")


if __name__ == "__main__":
    unittest.main()
