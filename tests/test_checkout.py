import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cap_costs_1800_cents(self):
        result = checkout([("cap", 2)])
        self.assertEqual(result["items"], 3600)
        self.assertEqual(result["total"], 3600 + 495)


if __name__ == "__main__":
    unittest.main()
