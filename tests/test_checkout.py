import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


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
        self.assertEqual(
            checkout([("mug", 2), ("tee", 2)]),
            {"items": 7400, "shipping": 0, "discount": 300, "total": 7100},
        )

    def test_no_discount_without_both_products(self):
        for cart, items, shipping in [
            ([], 0, 495),
            ([("mug", 2)], 2400, 495),
            ([("tee", 1), ("poster", 1)], 3500, 495),
            ([("mug", 1), ("tee", 0)], 1200, 495),
            ([("mug", 0), ("tee", 3)], 7500, 0),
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

    def test_shipping_is_decided_before_the_discount(self):
        # No bundle totals 5001 to 5300 at current prices, so set one that does.
        with mock.patch.dict(PRICES, {"poster": 1500}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1), ("poster", 1)]),
                {"items": 5200, "shipping": 0, "discount": 300, "total": 4900},
            )

    def test_cart_can_be_an_iterator_that_reuses_its_pair(self):
        def lines():
            line = ["mug", 1]
            yield line
            line[0] = "tee"
            yield line

        self.assertEqual(
            checkout(lines()),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )


if __name__ == "__main__":
    unittest.main()
