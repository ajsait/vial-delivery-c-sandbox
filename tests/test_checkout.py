import unittest
from unittest.mock import patch

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_bundle_takes_discount_off_total(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_bundle_discount_applies_once_per_cart(self):
        for cart in (
            [("mug", 2), ("tee", 2)],
            [("tee", 1), ("mug", 1), ("tee", 1), ("mug", 1)],
        ):
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {"items": 7400, "shipping": 0, "discount": 300, "total": 7100},
                )

    def test_bundle_discount_applies_to_one_shot_iterator(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_cart_without_bundle_is_unchanged(self):
        for cart, items, shipping in (
            ([], 0, 495),
            ([("mug", 2)], 2400, 495),
            ([("tee", 2)], 5000, 495),
            ([("tee", 3)], 7500, 0),
            ([("mug", 1), ("poster", 1)], 2200, 495),
            ([("tee", 1), ("poster", 1)], 3500, 495),
        ):
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {
                        "items": items,
                        "shipping": shipping,
                        "discount": 0,
                        "total": items + shipping,
                    },
                )

    def test_zero_quantity_does_not_complete_bundle(self):
        for cart in ([("mug", 0), ("tee", 1)], [("mug", 1), ("tee", 0)]):
            with self.subTest(cart=cart):
                self.assertEqual(checkout(cart)["discount"], 0)

    def test_shipping_is_decided_before_discount(self):
        # No bundle at current prices lands just above the threshold, so set one:
        # 5200 before the discount ships free; 4900 after it would not.
        with patch.dict(PRICES, {"poster": 1500}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1), ("poster", 1)]),
                {"items": 5200, "shipping": 0, "discount": 300, "total": 4900},
            )


if __name__ == "__main__":
    unittest.main()
