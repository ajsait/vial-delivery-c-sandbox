import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1650)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class ThresholdTest(unittest.TestCase):
    def test_free_shipping_at_exactly_5000(self):
        self.assertEqual(checkout([("tee", 2)])["shipping"], 0)
