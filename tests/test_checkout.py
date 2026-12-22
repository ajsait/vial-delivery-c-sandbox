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
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_shipping_decided_on_undiscounted_items(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("poster", 2)]),
            {"items": 5700, "shipping": 0, "discount": 300, "total": 5400},
        )

    def test_free_shipping_even_when_discount_drops_below_threshold(self):
        with mock.patch.dict(checkout_module.PRICES, {"mug": 1200, "tee": 4000}):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(result["items"], 5200)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 4900)

    def test_bundle_detected_when_cart_is_an_iterator(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)

    def test_zero_quantity_does_not_count_towards_bundle(self):
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)

    def test_carts_without_bundle_are_unchanged(self):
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


if __name__ == "__main__":
    unittest.main()
