import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_discount_on_free_shipping_cart(self):
        self.assertEqual(checkout([("tee", 3)], member=True)["discount"], 750)

    def test_member_discount_excludes_shipping(self):
        self.assertEqual(
            checkout([("mug", 1)], member=True),
            {"items": 1200, "shipping": 495, "discount": 120, "total": 1575},
        )

    def test_member_discount_at_free_shipping_threshold(self):
        self.assertEqual(
            checkout([("tee", 2)], member=True),
            {"items": 5000, "shipping": 495, "discount": 500, "total": 4995},
        )


if __name__ == "__main__":
    unittest.main()
