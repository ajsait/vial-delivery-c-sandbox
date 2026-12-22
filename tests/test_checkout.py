import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_of_exactly_free_shipping_threshold_ships_free(self):
        cart = checkout([("tee", 2)])
        self.assertEqual(cart["items"], 5000)
        self.assertEqual(cart["shipping"], 0)


if __name__ == "__main__":
    unittest.main()
