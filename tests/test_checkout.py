import unittest
from unittest import mock

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_mug_and_tee_get_bundle_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_bundle_discount_applies_once_per_cart(self):
        self.assertEqual(
            checkout([("tee", 2), ("mug", 1), ("poster", 1), ("mug", 2)]),
            {"items": 9600, "shipping": 0, "discount": 300, "total": 9300},
        )

    def test_bundle_discount_applies_to_an_iterator(self):
        self.assertEqual(checkout(iter([("mug", 1), ("tee", 1)]))["discount"], 300)

    def test_carts_without_the_bundle_are_unchanged(self):
        for cart, items, shipping in [
            ([], 0, 495),
            ([("mug", 2)], 2400, 495),
            ([("tee", 1), ("poster", 1)], 3500, 495),
            ([("tee", 3)], 7500, 0),
            ([("mug", 1), ("tee", 0)], 1200, 495),
            ([("mug", 0), ("tee", 1)], 2500, 495),
        ]:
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

    def test_shipping_is_decided_before_the_discount(self):
        # 3700 is above the lowered threshold, 3400 after the discount is not.
        with mock.patch("shop.checkout.FREE_SHIPPING_FROM", 3600):
            self.assertEqual(checkout([("mug", 1), ("tee", 1)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()
