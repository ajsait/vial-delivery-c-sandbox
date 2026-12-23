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
        result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 3700, "shipping": 495, "discount": 300, "total": 3895}
        )

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 2), ("tee", 3)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["items"], 9900)
        self.assertEqual(result["total"], 9900 + 0 - 300)

    def test_one_shot_iterable_cart_gets_discount(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual(
            result, {"items": 3700, "shipping": 495, "discount": 300, "total": 3895}
        )

    def test_rows_are_read_once_in_order(self):
        def reused_row():
            row = ["mug", 1]
            yield row
            row[0] = "tee"
            yield row

        result = checkout(reused_row())
        self.assertEqual(
            result, {"items": 3700, "shipping": 495, "discount": 300, "total": 3895}
        )

    def test_shipping_decided_on_pre_discount_items(self):
        with mock.patch.dict(checkout_module.PRICES, {"mug": 2600, "tee": 2500}):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 5100, "shipping": 0, "discount": 300, "total": 4800}
        )

    def test_carts_without_bundle_unchanged(self):
        cases = {
            "mug only": ([("mug", 1)], 1200, 495),
            "tee only": ([("tee", 1)], 2500, 495),
            "poster only": ([("poster", 2)], 2000, 495),
            "two tees": ([("tee", 3)], 7500, 0),
            "zero mugs": ([("mug", 0), ("tee", 1)], 2500, 495),
            "zero tees": ([("mug", 1), ("tee", 0)], 1200, 495),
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


if __name__ == "__main__":
    unittest.main()
