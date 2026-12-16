import unittest
from unittest.mock import patch

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_single_bundle_discount(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_multiple_bundles_receive_one_discount(self):
        self.assertEqual(
            checkout([("mug", 2), ("tee", 2), ("mug", 1)]),
            {"items": 8600, "shipping": 0, "discount": 300, "total": 8300},
        )

    def test_carts_without_a_bundle(self):
        for cart, items in (
            ([], 0),
            ([("mug", 1)], 1200),
            ([("tee", 2)], 5000),
            ([("mug", 0), ("tee", 1)], 2500),
            ([("mug", 1), ("tee", 0)], 1200),
        ):
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": 495, "discount": 0, "total": items + 495},
                )

    def test_shipping_uses_subtotal_before_discount(self):
        with patch("shop.checkout.FREE_SHIPPING_FROM", 3500):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1)]),
                {"items": 3700, "shipping": 0, "discount": 300, "total": 3400},
            )


if __name__ == "__main__":
    unittest.main()
