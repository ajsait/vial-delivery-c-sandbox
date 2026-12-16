import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_at_free_shipping_threshold_ships_free(self):
        order = checkout([("tee", 2)])
        self.assertEqual(order["items"], 5000)
        self.assertEqual(order["shipping"], 0)


if __name__ == "__main__":
    unittest.main()
