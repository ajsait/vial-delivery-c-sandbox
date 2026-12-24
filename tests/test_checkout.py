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
        result = checkout([("mug", 3), ("tee", 2)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 8600 + 0 - 300)

    def test_zero_quantity_line_does_not_qualify(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_shipping_decided_on_items_before_discount(self):
        with mock.patch.dict("shop.checkout.PRICES", {"mug": 2600}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1)]),
                {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
            )

    def test_bundle_discount_with_one_shot_iterable_cart(self):
        self.assertEqual(checkout(iter([("mug", 1), ("tee", 1)]))["discount"], 300)

    def test_bundle_qualifies_per_line(self):
        self.assertEqual(
            checkout([("mug", 1), ("mug", -1), ("tee", 1)])["discount"], 300
        )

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
