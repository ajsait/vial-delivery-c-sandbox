import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_of_exactly_5000_ships_free(self):
        self.assertEqual(checkout([("tee", 2)])["shipping"], 0)

    def test_cart_under_5000_pays_shipping(self):
        result = checkout([("tee", 1), ("mug", 1), ("poster", 1)])  # 4700
        self.assertEqual(result["shipping"], 495)


if __name__ == "__main__":
    unittest.main()
