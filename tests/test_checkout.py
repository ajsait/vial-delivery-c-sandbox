import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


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
            checkout([("mug", 2), ("tee", 2)]),
            {"items": 7400, "shipping": 0, "discount": 300, "total": 7100},
        )

    def test_no_discount_without_bundle(self):
        for cart, items, shipping in [
            ([], 0, 495),
            ([("mug", 2)], 2400, 495),
            ([("tee", 3)], 7500, 0),
            ([("tee", 2)], 5000, 495),
            ([("mug", 1), ("poster", 1)], 2200, 495),
            ([("mug", 1), ("tee", 0)], 1200, 495),
            ([("mug", 0), ("tee", 1)], 2500, 495),
        ]:
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(cart),
                    {"items": items, "shipping": shipping, "discount": 0, "total": items + shipping},
                )

    def test_shipping_is_decided_before_discount(self):
        # No current price mix lands within 300 cents above the threshold.
        with mock.patch.dict(PRICES, {"poster": 1400}):
            self.assertEqual(
                checkout([("mug", 1), ("tee", 1), ("poster", 1)]),
                {"items": 5100, "shipping": 0, "discount": 300, "total": 4800},
            )

    def test_reads_streamed_cart_once(self):
        def lines():
            line = ["mug", 1]
            yield line
            line[0] = "tee"
            yield line

        self.assertEqual(checkout(lines())["total"], 3895)
        self.assertEqual(checkout([iter(("mug", 1))])["total"], 1695)


if __name__ == "__main__":
    unittest.main()
