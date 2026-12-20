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
    def test_mug_and_tee_get_discount_off_total(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 3), ("tee", 2), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], result["items"] + result["shipping"] - 300)

    def test_carts_without_bundle_are_unchanged(self):
        cases = {
            "only mugs": ([("mug", 2)], 2400, 495),
            "only tees": ([("tee", 3)], 7500, 0),
            "zero-quantity tee": ([("mug", 1), ("tee", 0)], 1200, 495),
            "zero-quantity mug": ([("mug", 0), ("tee", 1), ("poster", 1)], 3500, 495),
            "empty": ([], 0, 495),
        }
        for name, (cart, items, shipping) in cases.items():
            with self.subTest(name):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )

    def test_shipping_decided_on_items_before_discount(self):
        # items 5200 > 5000 ships free even though items - discount = 4900.
        with mock.patch.dict(checkout_module.PRICES, {"poster": 1500}):
            result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual(result["items"], 5200)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 4900)

    def test_discounted_bundle_under_threshold_pays_shipping(self):
        result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual((result["items"], result["shipping"]), (4700, 495))
        self.assertEqual(result["total"], 4895)

    def test_bundle_at_free_shipping_threshold_pays_shipping(self):
        # items exactly 5000 is not above the threshold, discount or not.
        with mock.patch.dict(checkout_module.PRICES, {"poster": 1300}):
            result = checkout([("mug", 1), ("tee", 1), ("poster", 1)])
        self.assertEqual((result["items"], result["shipping"]), (5000, 495))
        self.assertEqual(result["total"], 5195)

    def test_cart_may_be_a_one_shot_iterable(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)


if __name__ == "__main__":
    unittest.main()
