import unittest
from unittest import mock

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    def test_mug_and_tee_get_300_off(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):
        result = checkout([("mug", 2), ("tee", 3)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 9900 - 300)

    def test_carts_without_bundle_are_unchanged(self):
        cases = {
            (("mug", 1),): {"items": 1200, "shipping": 495, "total": 1695},
            (("tee", 3),): {"items": 7500, "shipping": 0, "total": 7500},
            (("poster", 2),): {"items": 2000, "shipping": 495, "total": 2495},
            (): {"items": 0, "shipping": 495, "total": 495},
        }
        for cart, expected in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(checkout(list(cart)), {**expected, "discount": 0})

    def test_zero_quantity_line_does_not_qualify(self):
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_shipping_is_decided_before_discount(self):
        # items is the pre-discount subtotal and decides shipping.
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("poster", 2)]),
            {"items": 5700, "shipping": 0, "discount": 300, "total": 5400},
        )
        # items 6200; ships free.
        self.assertEqual(
            checkout([("mug", 1), ("tee", 2)]),
            {"items": 6200, "shipping": 0, "discount": 300, "total": 5900},
        )

    def test_shipping_ignores_discount_near_threshold(self):
        # No real cart lands between threshold and threshold + 300 at current
        # prices, so move the threshold: items 5700 > 5500 but 5400 is not.
        with mock.patch("shop.checkout.FREE_SHIPPING_FROM", 5500):
            result = checkout([("mug", 1), ("tee", 1), ("poster", 2)])
        self.assertEqual(result["shipping"], 0)
        self.assertEqual(result["total"], 5400)

    def test_cart_may_be_a_one_shot_iterator(self):
        self.assertEqual(checkout(iter([("mug", 1), ("tee", 1)]))["total"], 3895)

    def test_bundle_below_threshold_pays_shipping(self):
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1), ("poster", 1)]),
            {"items": 4700, "shipping": 495, "discount": 300, "total": 4895},
        )

    def test_bundle_skus_split_across_lines_qualify(self):
        self.assertEqual(
            checkout([("mug", 0), ("tee", 1), ("mug", 1)])["discount"], 300
        )


if __name__ == "__main__":
    unittest.main()
