import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_get_bundle_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        self.assertEqual(
            checkout([("mug", 3), ("tee", 1), ("tee", 1)]),
            {"items": 8600, "shipping": 0, "discount": 300, "total": 8300},
        )

    def test_discount_applies_once_with_multiple_quantities(self):
        self.assertEqual(
            checkout([("mug", 3), ("tee", 2)]),
            {"items": 8600, "shipping": 0, "discount": 300, "total": 8300},
        )

    def test_single_pass_cart_gets_discount(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_items_stay_before_discount_and_ship_free_above_threshold(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 2)]),
            {"items": 6200, "shipping": 0, "discount": 300, "total": 5900},
        )

    def test_shipping_is_decided_on_items_before_discount(self):
        # Current prices cannot land items in (5000, 5300], so adjust them:
        # items 5100 ships free even though items - discount = 4800.
        with mock.patch.dict(PRICES, {"mug": 2600, "tee": 2500}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1)]),
                {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
            )

    def test_carts_without_bundle_have_zero_discount_and_are_unchanged(self):
        cases = {
            (("mug", 1),): (1200, 495),
            (("tee", 1),): (2500, 495),
            (("tee", 3),): (7500, 0),
            (("poster", 2),): (2000, 495),
            (("mug", 2), ("poster", 1)): (3400, 495),
            (("mug", 1), ("tee", 0)): (1200, 495),
            (("mug", 0), ("tee", 1)): (2500, 495),
        }
        for cart, (items, shipping) in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(list(cart)),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )


if __name__ == "__main__":
    unittest.main()
