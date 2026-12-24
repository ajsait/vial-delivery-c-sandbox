import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_bundle_takes_300_off(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_bundle_discount_applies_once_per_cart(self):
        expected = {"items": 7400, "shipping": 0, "discount": 300, "total": 7100}
        self.assertEqual(checkout([("mug", 2), ("tee", 2)]), expected)
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("mug", 1), ("tee", 1)]), expected
        )

    def test_each_cart_line_is_read_once(self):
        def reused_line():
            line = ["mug", 1]
            yield line
            line[0] = "tee"
            yield line

        carts = {
            "iterator": iter([("mug", 1), ("tee", 1)]),
            "one-shot lines": [iter(("mug", 1)), iter(("tee", 1))],
            "reused line": reused_line(),
        }
        for name, cart in carts.items():
            with self.subTest(name):
                self.assertEqual(
                    checkout(cart),
                    {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
                )

    def test_no_bundle_no_discount(self):
        cases = [
            ([], 0, 495),
            ([("mug", 2)], 2400, 495),
            ([("tee", 3)], 7500, 0),
            ([("mug", 1), ("poster", 1)], 2200, 495),
            ([("mug", 1), ("tee", 0)], 1200, 495),
            ([("mug", 0), ("tee", 1)], 2500, 495),
        ]
        for cart, items, shipping in cases:
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {
                        "items": items,
                        "shipping": shipping,
                        "discount": 0,
                        "total": items + shipping,
                    },
                )

    def test_shipping_is_decided_before_the_discount(self):
        # 5200 is above the free-shipping threshold; 4900 after discount is not.
        with mock.patch.dict(PRICES, {"tee": 4000}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1)]),
                {"items": 5200, "shipping": 0, "discount": 300, "total": 4900},
            )


if __name__ == "__main__":
    unittest.main()
