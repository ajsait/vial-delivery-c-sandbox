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
        self.assertEqual(result["total"], 9900 + 0 - 300)

    def test_order_and_split_lines_do_not_matter(self):
        result = checkout([("tee", 1), ("poster", 1), ("mug", 1), ("mug", 1)])
        self.assertEqual(result["discount"], 300)

    def test_one_shot_iterator_cart_gets_discount(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3895)

    def test_carts_without_bundle_have_zero_discount(self):
        cases = {
            "mug only": ([("mug", 1)], 1200, 495),
            "tee only": ([("tee", 1)], 2500, 495),
            "mug and poster": ([("mug", 1), ("poster", 1)], 2200, 495),
            "tee with zero mugs": ([("tee", 3), ("mug", 0)], 7500, 0),
            "mug with zero tees": ([("mug", 1), ("tee", 0)], 1200, 495),
            "empty": ([], 0, 495),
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

    def test_shipping_is_decided_on_items_before_discount(self):
        # items 5100 is above the free-shipping threshold; items - discount
        # (4800) is not. Shipping must still be free.
        prices = {"mug": 1200, "tee": 3900}
        with mock.patch.dict(checkout_module.PRICES, prices):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result,
            {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
        )


if __name__ == "__main__":
    unittest.main()
