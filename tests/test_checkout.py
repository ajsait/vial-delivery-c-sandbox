import unittest

from shop.checkout import checkout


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
        result = checkout([("mug", 3), ("tee", 2)])
        self.assertEqual(result["discount"], 300)
        self.assertEqual(result["total"], 8600 - 300)

    def test_carts_without_bundle_are_unchanged(self):
        cases = {
            (("mug", 1),): (1200, 495),
            (("tee", 1),): (2500, 495),
            (("poster", 2),): (2000, 495),
            (("tee", 3),): (7500, 0),
            (("mug", 1), ("poster", 1)): (2200, 495),
        }
        for cart, (items, shipping) in cases.items():
            with self.subTest(cart=cart):
                self.assertEqual(
                    checkout(list(cart)),
                    {"items": items, "shipping": shipping,
                     "discount": 0, "total": items + shipping},
                )

    def test_one_pass_iterable_cart_gets_discount(self):
        result = checkout(iter([("mug", 1), ("tee", 1)]))
        self.assertEqual((result["discount"], result["total"]), (300, 3895))

    def test_zero_quantity_line_does_not_qualify(self):
        self.assertEqual(checkout([("mug", 0), ("tee", 1)])["discount"], 0)
        self.assertEqual(checkout([("mug", 1), ("tee", 0)])["discount"], 0)

    def test_shipping_decided_on_items_before_discount(self):
        below = checkout([("mug", 2), ("tee", 1)])
        self.assertEqual((below["items"], below["shipping"]), (4900, 495))
        self.assertEqual(below["total"], 4900 + 495 - 300)
        above = checkout([("mug", 1), ("tee", 2)])
        self.assertEqual(
            above, {"items": 6200, "shipping": 0, "discount": 300, "total": 5900}
        )


if __name__ == "__main__":
    unittest.main()
