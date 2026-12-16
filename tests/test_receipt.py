import unittest

from shop.receipt import receipt


class ReceiptTest(unittest.TestCase):
    def test_member_receipt(self):
        self.assertIn("Member discount (15%): -1125", receipt([("tee", 3)], member=True))

    def test_member_receipt_below_minimum(self):
        self.assertIn("Member discount (15%): -0", receipt([("mug", 1)], member=True))
