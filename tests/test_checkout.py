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
    """SPEC-001: mug + tee bundle discount."""

    def test_mug_and_tee_get_discount(self):  # AC-1
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):  # AC-2
        result = checkout([("mug", 2), ("tee", 3), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["items"], 3 * 1200 + 3 * 2500)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 3 * 1200 + 3 * 2500 - 300)

    def test_shipping_decided_on_pre_discount_items(self):  # AC-3
        with mock.patch.object(checkout_module, "FREE_SHIPPING_FROM", 3500):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(result["items"], 3700)
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3400)

    def test_cart_may_be_a_one_shot_iterator(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_zero_quantity_does_not_count(self):  # AC-4
        result = checkout([("mug", 1), ("tee", 0)])
        self.assertEqual(
            result, {"items": 1200, "shipping": 495, "discount": 0, "total": 1695}
        )

    def test_carts_without_bundle_unchanged(self):  # AC-5
        cases = {
            (("mug", 2),): (2400, 495),
            (("tee", 3),): (7500, 0),
            (("poster", 1), ("mug", 1)): (2200, 495),
            (("poster", 1), ("tee", 1)): (3500, 495),
            (("poster", 1),): (1000, 495),
            (): (0, 495),
        }
        for cart, (items, shipping) in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(list(cart)),
                    {
                        "items": items,
                        "shipping": shipping,
                        "discount": 0,
                        "total": items + shipping,
                    },
                )


if __name__ == "__main__":
    unittest.main()
