import unittest
from unittest import mock

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_bundle_takes_discount_off_total(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_bundle_discount_applies_once_per_cart(self):
        self.assertEqual(
            checkout([("tee", 2), ("mug", 3), ("mug", 1), ("poster", 1)]),
            {"items": 10800, "shipping": 0, "discount": 300, "total": 10500},
        )

    def test_carts_without_bundle_are_not_discounted(self):
        for cart, items, shipping in [
            ([], 0, 495),
            ([("mug", 2)], 2400, 495),
            ([("tee", 2)], 5000, 495),
            ([("mug", 1), ("poster", 1)], 2200, 495),
            ([("mug", 0), ("tee", 1)], 2500, 495),
            ([("mug", 1), ("tee", 0)], 1200, 495),
        ]:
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

    def test_shipping_is_decided_before_discount(self):
        # No bundle at current prices lands within 300 cents above the threshold.
        with mock.patch("shop.checkout.FREE_SHIPPING_FROM", 3500):
            self.assertEqual(checkout([("mug", 1), ("tee", 1)])["shipping"], 0)

    def test_cart_and_rows_are_read_once(self):
        def reused_row():
            row = ["mug", 1]
            yield row
            row[0] = "tee"
            yield row

        for name, cart in [
            ("iterator cart", iter([("mug", 1), ("tee", 1)])),
            ("iterator rows", [iter(("mug", 1)), iter(("tee", 1))]),
            ("reused row", reused_row()),
        ]:
            with self.subTest(name):
                self.assertEqual(
                    checkout(cart),
                    {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
                )


if __name__ == "__main__":
    unittest.main()
