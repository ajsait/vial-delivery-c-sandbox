import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class BundleDiscountTest(unittest.TestCase):
    """SPEC-001: mug + tee bundle discount."""

    def test_mug_and_tee_get_discount(self):  # AC-1
        self.assertEqual(
            checkout([("mug", 1), ("tee", 1)]),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_discount_applies_once_per_cart(self):  # AC-2
        self.assertEqual(checkout([("mug", 2), ("tee", 3)])["discount"], 300)

    def test_zero_quantity_does_not_qualify(self):  # AC-3
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)

    def test_shipping_decided_on_pre_discount_items(self):  # AC-4
        self.assertEqual(
            checkout([("mug", 1), ("tee", 2)]),
            {"items": 6200, "shipping": 0, "discount": 300, "total": 5900},
        )
        self.assertEqual(
            checkout([("mug", 2), ("tee", 1)]),
            {"items": 4900, "shipping": 495, "discount": 300, "total": 5095},
        )

    def test_one_shot_iterable_cart_gets_discount(self):
        self.assertEqual(
            checkout(iter([("mug", 1), ("tee", 1)])),
            {"items": 3700, "shipping": 495, "discount": 300, "total": 3895},
        )

    def test_carts_without_bundle_unchanged(self):  # AC-5
        cases = {
            (("mug", 1),): (1200, 495),
            (("tee", 3),): (7500, 0),
            (("poster", 1),): (1000, 495),
            (): (0, 495),
        }
        for cart, (items, shipping) in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(list(cart)),
                    {"items": items, "shipping": shipping, "discount": 0,
                     "total": items + shipping},
                )


if __name__ == "__main__":
    unittest.main()
