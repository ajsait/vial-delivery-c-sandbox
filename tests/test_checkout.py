import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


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
        result = checkout([("mug", 2), ("tee", 3), ("mug", 1)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 3 * 1200 + 3 * 2500 - 300)

    def test_zero_quantity_line_does_not_count(self):
        result = checkout([("mug", 0), ("tee", 1)])
        self.assertEqual(result["discount"], 0)
        self.assertEqual(result["total"], 2500 + 495)

    def test_shipping_decided_on_pre_discount_items(self):
        # No catalogue bundle cart lands in 5001..5300, so raise the mug price
        # to get items 5100: free shipping even though 5100 - 300 <= 5000.
        with mock.patch.dict(PRICES, {"mug": 2600}):
            result = checkout([("mug", 1), ("tee", 1)])
        self.assertEqual(
            result, {"items": 5100, "shipping": 0, "discount": 300, "total": 4800}
        )

    def test_bundle_below_threshold_pays_shipping(self):
        self.assertEqual(
            checkout([("mug", 2), ("tee", 1)]),
            {"items": 4900, "shipping": 495, "discount": 300, "total": 5095},
        )

    def test_one_shot_iterable_cart(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_cart_reusing_a_mutable_line(self):
        def lines():
            line = ["mug", 1]
            yield line
            line[0] = "tee"
            yield line

        self.assertEqual(
            checkout(lines()),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_carts_without_bundle_are_unchanged(self):
        self.assertEqual(
            checkout([("mug", 1)]),
            {"items": 1200, "shipping": 495, "discount": 0, "total": 1695},
        )
        self.assertEqual(
            checkout([("tee", 3), ("poster", 1)]),
            {"items": 8500, "shipping": 0, "discount": 0, "total": 8500},
        )
        self.assertEqual(
            checkout([]),
            {"items": 0, "shipping": 495, "discount": 0, "total": 495},
        )


if __name__ == "__main__":
    unittest.main()
