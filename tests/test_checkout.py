import unittest
from unittest import mock

from shop.checkout import checkout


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

    def test_bundle_discount_applies_to_an_iterator_cart(self):
        cart = [("mug", 1), ("tee", 1)]
        self.assertEqual(checkout(iter(cart)), checkout(cart))

    def test_each_cart_line_is_read_once_as_it_arrives(self):
        def reused_line():
            line = ["mug", 1]
            yield line
            line[0] = "tee"
            yield line

        expected = {"items": 3700, "shipping": 495, "discount": 300, "total": 3895}
        self.assertEqual(checkout(reused_line()), expected)
        self.assertEqual(checkout([iter(["mug", 1]), iter(["tee", 1])]), expected)

    def test_bundle_discount_applies_once_per_cart(self):
        expected = {"items": 7400, "shipping": 0, "discount": 300, "total": 7100}
        self.assertEqual(checkout([("mug", 2), ("tee", 2)]), expected)
        self.assertEqual(
            checkout([("tee", 1), ("mug", 1), ("tee", 1), ("mug", 1)]), expected
        )

    def test_no_discount_without_the_bundle(self):
        cases = [
            ([], 0, 495),
            ([("mug", 2)], 2400, 495),
            ([("tee", 1)], 2500, 495),
            ([("tee", 1), ("poster", 1)], 3500, 495),
            ([("mug", 1), ("tee", 0)], 1200, 495),
            ([("mug", 0), ("tee", 3)], 7500, 0),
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
        # No cart at current prices falls between, so lower the threshold.
        with mock.patch("shop.checkout.FREE_SHIPPING_FROM", 3500):
            self.assertEqual(checkout([("mug", 1), ("tee", 1)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()
