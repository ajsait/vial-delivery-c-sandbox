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
        self.assertEqual(checkout([("mug", 3), ("tee", 2)])["discount"], 300)
        result = checkout([("mug", 1), ("tee", 1), ("mug", 1), ("tee", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 7400 + 0 - 300)

    def test_items_is_pre_discount_and_shipping_uses_items(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 2)]),
            {"items": 6200, "shipping": 0, "discount": 300, "total": 5900},
        )
        # Over the free-shipping threshold only before the discount
        # (5700 > 5500 but 5700 - 300 = 5400 is not).
        with mock.patch.object(checkout_module, "FREE_SHIPPING_FROM", 5500):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1), ("poster", 2)]),
                {"items": 5700, "shipping": 0, "discount": 300, "total": 5400},
            )

    def test_accepts_one_shot_iterable(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_carts_without_bundle_unchanged(self):
        cases = {
            (("mug", 1),): (1200, 495),
            (("tee", 3),): (7500, 0),
            (("poster", 2),): (2000, 495),
            (("mug", 2), ("poster", 1)): (3400, 495),
            (): (0, 495),
        }
        for cart, (items, shipping) in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(list(cart)),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )

    def test_zero_quantity_line_does_not_count(self):
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)


if __name__ == "__main__":
    unittest.main()
