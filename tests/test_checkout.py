import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1795)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_cart_at_free_shipping_threshold_ships_free(self):
        self.assertEqual(
            checkout([("tee", 2)]), {"items": 5000, "shipping": 0, "total": 5000}
        )

    def test_cart_just_below_threshold_pays_shipping(self):
        self.assertEqual(
            checkout([("tee", 1), ("mug", 2)]),
            {"items": 4900, "shipping": 595, "total": 5495},
        )


if __name__ == "__main__":
    unittest.main()
