import unittest
from unittest import mock

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_mug_and_tee_get_bundle_discount(self):
        expected = {"items": 3700, "shipping": 495, "discount": 300, "total": 3895}
        self.assertEqual(checkout([("mug", 1), ("tee", 1)]), expected)
        self.assertEqual(checkout([("tee", 1), ("mug", 1)]), expected)

    def test_cart_and_its_lines_may_be_iterators(self):
        cart = iter([iter(("mug", 1)), iter(("tee", 1))])
        self.assertEqual(checkout(cart)["total"], 3895)

    def test_bundle_discount_applies_once_per_cart(self):
        self.assertEqual(
            checkout([("mug", 2), ("tee", 2)]),
            {"items": 7400, "shipping": 0, "discount": 300, "total": 7100},
        )

    def test_carts_without_bundle_are_unchanged(self):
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

    def test_shipping_is_decided_before_discount(self):
        # No real cart has items within 300 cents above the threshold.
        with mock.patch.dict("shop.checkout.PRICES", {"mug": 2600}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1)]),
                {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
            )


if __name__ == "__main__":
    unittest.main()
