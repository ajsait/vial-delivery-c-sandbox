import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_get_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 2), ("tee", 3), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_carts_without_bundle_get_zero_discount(self):
        cases = {
            "mug only": ([("mug", 1)], 1200, 495),
            "tee only": ([("tee", 1)], 2500, 495),
            "mug and poster": ([("mug", 1), ("poster", 1)], 2200, 495),
            "large tee only": ([("tee", 3)], 7500, 0),
            "empty": ([], 0, 495),
        }
        for name, (cart, items, shipping) in cases.items():
            with self.subTest(name):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )

    def test_one_shot_iterable_cart_gets_discount(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_zero_quantity_does_not_count_toward_bundle(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_shipping_is_decided_on_items_before_discount(self):
        # No bundle cart from the real catalogue lands in 5001..5300, so patch
        # prices: items 5100 > 5000 ships free though items - discount = 4800.
        with mock.patch.dict(PRICES, {"mug": 2600, "tee": 2500}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1)]),
                {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
            )

    def test_bundle_under_threshold_still_pays_shipping(self):
        result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual(result["items"], 4700)
        self.assertEqual(result["shipping"], 495)
        self.assertEqual(result["total"], 4700 + 495 - 300)


if __name__ == "__main__":
    unittest.main()
