import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_of_exactly_5000_ships_free(self):
        """Requirement: shipping is free from 5000 cents, inclusive."""
        self.assertEqual(checkout([("tee", 2)]),
                         {"items": 5000, "shipping": 0, "total": 5000})

    def test_cart_just_below_5000_pays_shipping(self):
        """Requirement: carts below 5000 cents pay 495 cents shipping."""
        self.assertEqual(checkout([("tee", 1), ("mug", 2)])["shipping"], 495)


if __name__ == "__main__":
    unittest.main()
