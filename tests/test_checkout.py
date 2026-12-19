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
        self.assertEqual(result["total"], 9900 + 0 - 300)

    def test_cart_may_be_a_one_shot_iterator(self):
        self.assertEqual(checkout(iter([("mug", 1), ("tee", 1)]))["total"], 3895)

    def test_cart_generator_may_reuse_one_mutable_line(self):
        def lines():
            line = ["mug", 1]
            yield line
            line[0] = "tee"
            yield line

        self.assertEqual(
            checkout(lines()),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_zero_quantity_line_does_not_count(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_shipping_decided_on_items_before_discount(self):
        # Items 5200 (> 5000) ship free even though items - discount is 4900.
        with mock.patch.dict(checkout_module.PRICES, {"mug": 1200, "tee": 4000}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1)]),
                {"items": 5200, "shipping": 0, "discount": 300, "total": 4900},
            )

    def test_carts_without_bundle_are_unchanged(self):
        cases = {
            (("mug", 2),): (2400, 495),
            (("tee", 3),): (7500, 0),
            (("poster", 2),): (2000, 495),
            (("poster", 1), ("mug", 1)): (2200, 495),
            (("poster", 1), ("tee", 1)): (3500, 495),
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
