import unittest

from shop.receipt import receipt


class ReceiptTest(unittest.TestCase):
    def test_member_receipt(self):
        self.assertIn("Member discount (10%): -750", receipt([("tee", 3)], member=True))
