import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class ThresholdTest(unittest.TestCase):
    def test_cart_just_below_5000_pays_shipping(self):
        result = checkout([("mug", 2), ("tee", 1)])

        self.assertEqual(result["items"], 4900)
        self.assertEqual(result["shipping"], 495)

    def test_free_shipping_at_exactly_5000(self):
        self.assertEqual(checkout([("tee", 2)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()
