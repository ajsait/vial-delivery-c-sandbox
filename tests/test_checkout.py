import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class CapTest(unittest.TestCase):
    def test_cap_price(self):
        self.assertEqual(checkout([("cap", 1)])["items"], 1800)

    def test_cap_and_tee_pay_shipping(self):
        receipt = checkout([("cap", 1), ("tee", 1)])
        self.assertEqual(receipt["items"], 4300)
        self.assertEqual(receipt["shipping"], 495)
