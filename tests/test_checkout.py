import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_mug_and_tee_get_bundle_discount(self):
        cart = iter([("mug", 1), ("tee", 1)])
        self.assertEqual(
            checkout(cart),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_bundle_discount_applies_once_with_multiple_pairs(self):
        cart = [("mug", 2), ("tee", 1), ("tee", 1)]
        self.assertEqual(
            checkout(cart),
            {"items": 7400, "shipping": 0, "discount": 300, "total": 7100},
        )

    def test_shipping_uses_subtotal_before_discount(self):
        cart = [("mug", 3), ("tee", 1), ("poster", -1)]
        self.assertEqual(
            checkout(cart),
            {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
        )

    def test_missing_or_zero_quantity_bundle_products_get_no_discount(self):
        cases = [
            ([], 0, 495),
            ([("mug", 1)], 1200, 1695),
            ([("tee", 2)], 5000, 5495),
            ([("mug", 0), ("tee", 1)], 2500, 2995),
            ([("mug", 1), ("tee", 0)], 1200, 1695),
        ]
        for cart, items, total in cases:
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": 495, "discount": 0, "total": total},
                )


if __name__ == "__main__":
    unittest.main()
