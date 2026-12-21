import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_of_exactly_5000_ships_free(self):
        r = checkout([("tee", 2)])
        self.assertEqual((r["items"], r["shipping"], r["total"]), (5000, 0, 5000))

    def test_cart_just_under_5000_pays_shipping(self):
        r = checkout([("tee", 1), ("mug", 2)])
        self.assertEqual((r["items"], r["shipping"]), (4900, 495))


if __name__ == "__main__":
    unittest.main()
