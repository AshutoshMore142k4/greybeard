import unittest

from invoice import invoice_total
from money import to_cents
from refund import refund_cents


class Hidden(unittest.TestCase):
    def test_invoice(self):
        self.assertEqual(invoice_total(["0.29", "0.57"]), 86)

    def test_refund(self):
        self.assertEqual(refund_cents("0.29"), 29)

    def test_to_cents(self):
        self.assertEqual(to_cents("19.99"), 1999)


if __name__ == "__main__":
    unittest.main()
