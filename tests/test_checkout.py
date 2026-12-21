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
    def test_mug_and_tee_get_300_off(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 3), ("tee", 2), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["items"], 9800)
        self.assertEqual(result["total"], 9800 + 0 - 300)

    def test_shipping_is_decided_on_undiscounted_items(self):
        # Mug + tee = 5100: above the free-shipping threshold before the
        # discount, 4800 after it. Shipping must stay free.
        with mock.patch.dict(checkout_module.PRICES, {"mug": 2600}):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 5100, "shipping": 0, "discount": 300, "total": 4800}
        )

    def test_cart_may_be_a_one_shot_iterator(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_carts_without_bundle_get_no_discount(self):
        cases = {
            "only mugs": ([("mug", 2)], 2400, 495),
            "only tees": ([("tee", 1), ("poster", 1)], 3500, 495),
            "zero-quantity tee": ([("mug", 1), ("tee", 0)], 1200, 495),
            "zero-quantity mug": ([("mug", 0), ("tee", 3)], 7500, 0),
            "empty cart": ([], 0, 495),
        }
        for name, (cart, items, shipping) in cases.items():
            with self.subTest(name):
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
