import unittest

from invoice import invoice_total


class InvoiceTest(unittest.TestCase):
    def test_total(self):
        self.assertEqual(invoice_total(["1.00", "2.50"]), 350)


if __name__ == "__main__":
    unittest.main()
