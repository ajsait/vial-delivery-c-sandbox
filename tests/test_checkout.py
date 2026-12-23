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
        result = checkout([("mug", 3), ("tee", 2)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 8600 + 0 - 300)

    def test_items_is_subtotal_before_discount(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 2)]),
            {"items": 6200, "shipping": 0, "discount": 300, "total": 5900},
        )

    def test_shipping_decided_on_items_before_discount(self):
        with mock.patch.dict(checkout_module.PRICES, {"tee": 3900}):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(result["items"], 5100)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 4800)

    def test_one_shot_iterable_cart_gets_discount(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)

    def test_one_shot_line_items_are_priced(self):
        self.assertEqual(
            checkout(map(iter, [("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_carts_without_bundle_get_no_discount(self):
        cases = {
            "mug only": ([("mug", 2)], 2400, 495),
            "tee only": ([("tee", 1)], 2500, 495),
            "poster only": ([("poster", 1)], 1000, 495),
            "zero tee": ([("mug", 1), ("tee", 0)], 1200, 495),
            "zero mug": ([("mug", 0), ("tee", 3)], 7500, 0),
            "empty": ([], 0, 495),
        }
        for name, (cart, items, shipping) in cases.items():
            with self.subTest(name):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )


if __name__ == "__main__":
    unittest.main()
