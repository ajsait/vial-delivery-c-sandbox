import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)

    def test_non_member_result_is_unchanged(self):
        self.assertEqual(
            checkout([("mug", 1)]), {"items": 1200, "shipping": 495, "total": 1695}
        )


class MemberTest(unittest.TestCase):
    def assertCents(self, result):
        for key, value in result.items():
            self.assertIs(type(value), int, key)

    def test_member_discount_excludes_shipping(self):
        r = checkout([("mug", 1)], member=True)
        self.assertEqual(r, {"items": 1200, "shipping": 495, "discount": 120, "total": 1575})
        self.assertCents(r)

    def test_member_shipping_matches_non_member(self):
        for cart in ([("poster", 5)], [("tee", 3)]):
            with self.subTest(cart=cart):
                r = checkout(cart, member=True)
                self.assertEqual(r["shipping"], checkout(cart)["shipping"])
                self.assertEqual(r["total"], r["items"] - r["discount"] + r["shipping"])
                self.assertCents(r)


if __name__ == "__main__":
    unittest.main()
