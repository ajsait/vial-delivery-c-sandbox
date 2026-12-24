import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_of_exactly_threshold_ships_free(self):
        """Requirement: shipping is free from 5000 cents, so a cart of exactly 5000 cents ships free."""
        result = checkout([("tee", 2)])
        self.assertEqual(result["items"], 5000)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 5000)

    def test_cart_just_below_threshold_pays_shipping(self):
        """Requirement: carts below 5000 cents pay the 495-cent shipping charge."""
        result = checkout([("tee", 1), ("mug", 1), ("poster", 1)])
        self.assertEqual(result["items"], 4700)
        self.assertEqual(result["shipping"], 495)


if __name__ == "__main__":
    unittest.main()
