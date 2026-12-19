import unittest
from unittest import mock

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_take_300_off(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        self.assertEqual(
            checkout([("mug", 3), ("tee", 2)]),
            {"items": 8600, "shipping": 0, "discount": 300, "total": 8300},
        )

    def test_cart_may_be_a_one_shot_iterator(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_bundle_lines_in_any_order_and_split(self):
        result = checkout([("tee", 1), ("poster", 1), ("mug", 1), ("mug", 1)])
        self.assertEqual(result["discount"], 300)

    def test_items_stay_pre_discount_and_drive_shipping(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 2)]),
            {"items": 6200, "shipping": 0, "discount": 300, "total": 5900},
        )
        self.assertEqual(
            checkout([("mug", 2), ("tee", 1)]),
            {"items": 4900, "shipping": 495, "discount": 300, "total": 5095},
        )

    def test_free_shipping_decided_before_discount(self):
        # No real price mix lands items in 5001..5300, so set prices for it.
        with mock.patch.dict("shop.checkout.PRICES", {"mug": 2600, "tee": 2500}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1)]),
                {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
            )

    def test_carts_without_bundle_are_unchanged(self):
        cases = [
            ([("mug", 1)], 1200, 495),
            ([("tee", 3)], 7500, 0),
            ([("mug", 1), ("poster", 1)], 2200, 495),
            ([("mug", 2), ("tee", 0)], 2400, 495),
            ([("mug", 0), ("tee", 1)], 2500, 495),
            ([], 0, 495),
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


if __name__ == "__main__":
    unittest.main()
