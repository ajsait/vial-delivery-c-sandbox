import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_mug_and_tee_get_bundle_discount(self):
        expected = {"items": 3700, "shipping": 495, "discount": 300, "total": 3895}
        self.assertEqual(checkout([("mug", 1), ("tee", 1)]), expected)
        self.assertEqual(checkout([("tee", 1), ("mug", 1)]), expected)

    def test_bundle_discount_applies_to_one_shot_iterators(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_bundle_discount_applies_once_per_cart(self):
        self.assertEqual(
            checkout([("mug", 2), ("tee", 2), ("mug", 1), ("poster", 1)]),
            {"items": 9600, "shipping": 0, "discount": 300, "total": 9300},
        )

    def test_carts_without_bundle_are_not_discounted(self):
        cases = [
            ([], 0, 495),
            ([("mug", 2)], 2400, 495),
            ([("tee", 3)], 7500, 0),
            ([("mug", 1), ("poster", 1)], 2200, 495),
            ([("tee", 1), ("poster", 1)], 3500, 495),
            ([("mug", 0), ("tee", 1)], 2500, 495),
            ([("mug", 1), ("tee", 0)], 1200, 495),
        ]
        for cart, items, shipping in cases:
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

    def test_shipping_is_decided_before_bundle_discount(self):
        # No bundle cart at current prices lands within 300 cents above the threshold.
        with mock.patch.dict(PRICES, {"mug": 2700}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1)]),
                {"items": 5200, "shipping": 0, "discount": 300, "total": 4900},
            )


if __name__ == "__main__":
    unittest.main()
