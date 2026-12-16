import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_cart_at_free_shipping_threshold_ships_free(self):
        result = checkout([("tee", 2)])
        self.assertEqual((result["shipping"], result["total"]), (0, 5000))

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()
