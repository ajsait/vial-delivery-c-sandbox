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
            checkout([("mug", 2), ("tee", 3), ("mug", 1), ("poster", 1)]),
            {"items": 12100, "shipping": 0, "discount": 300, "total": 11800},
        )

    def test_no_discount_without_both_products(self):
        for cart, items, shipping in [
            ([], 0, 495),
            ([("mug", 2)], 2400, 495),
            ([("tee", 1), ("poster", 1)], 3500, 495),
            ([("mug", 1), ("tee", 0)], 1200, 495),
            ([("mug", 0), ("tee", 3)], 7500, 0),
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
        # No cart falls in this gap at current prices, so move the threshold.
        with mock.patch("shop.checkout.FREE_SHIPPING_FROM", 3600):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 3700, "shipping": 0, "discount": 300, "total": 3400}
        )

    def test_one_shot_iterable_cart(self):
        cart = iter([("mug", 1), ("tee", 1)])
        self.assertEqual(checkout(cart)["total"], 3895)


if __name__ == "__main__":
    unittest.main()
