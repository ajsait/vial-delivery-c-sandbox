import unittest
from unittest import mock

from shop import checkout as checkout_module
from shop.checkout import checkout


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
        result = checkout([("mug", 2), ("tee", 3)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["items"], 9900)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 9600)

    def test_zero_quantity_does_not_qualify(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_shipping_decided_on_items_before_discount(self):
        # No real-SKU bundle cart lands in (5000, 5300], so use test prices.
        prices = {"mug": 1000, "tee": 4100, "poster": 1000}
        with mock.patch.dict(checkout_module.PRICES, prices):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 5100, "shipping": 0, "discount": 300, "total": 4800}
        )

    def test_one_shot_iterable_cart_gets_discount(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_carts_without_bundle_unchanged(self):
        for cart, expected in [
            ([], {"items": 0, "shipping": 495, "discount": 0, "total": 495}),
            ([("mug", 3)], {"items": 3600, "shipping": 495, "discount": 0, "total": 4095}),
            ([("tee", 3)], {"items": 7500, "shipping": 0, "discount": 0, "total": 7500}),
            (
                [("mug", 1), ("poster", 1)],
                {"items": 2200, "shipping": 495, "discount": 0, "total": 2695},
            ),
        ]:
            with self.subTest(cart=cart):
                self.assertEqual(checkout(cart), expected)


if __name__ == "__main__":
    unittest.main()
