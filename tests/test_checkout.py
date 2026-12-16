import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_mug_and_tee_get_one_bundle_discount(self):
        cart = iter([("mug", 1), ("tee", 1)])
        self.assertEqual(
            checkout(cart),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )
        self.assertEqual(
            checkout([("tee", 2), ("mug", 2)]),
            {"items": 7400, "shipping": 0, "discount": 300, "total": 7100},
        )

    def test_carts_without_bundle_have_zero_discount(self):
        for cart, items in (
            ([], 0),
            ([("mug", 1), ("poster", 1)], 2200),
            ([("tee", 1), ("poster", 1)], 3500),
            ([("mug", 1), ("tee", 0)], 1200),
            ([("mug", 0), ("tee", 1)], 2500),
        ):
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": 495, "discount": 0, "total": items + 495},
                )

    def test_shipping_uses_subtotal_before_discount(self):
        self.assertEqual(
            checkout([("mug", 3), ("tee", 1), ("poster", -1)]),
            {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
        )
        self.assertEqual(
            checkout([("tee", 2)]),
            {"items": 5000, "shipping": 495, "discount": 0, "total": 5495},
        )

    def test_offsetting_lines_can_remove_bundle_eligibility(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("mug", -1)]),
            {"items": 2500, "shipping": 495, "discount": 0, "total": 2995},
        )


if __name__ == "__main__":
    unittest.main()
