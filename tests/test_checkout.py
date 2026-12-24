import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_discount_on_free_shipping_cart(self):
        result = checkout([("tee", 3)], member=True)
        self.assertEqual(result["discount"], 750)
        self.assertEqual(result["total"], 6750)

    def test_member_discount_excludes_shipping(self):
        result = checkout([("mug", 1)], member=True)
        self.assertEqual(result["shipping"], 495)
        self.assertEqual(result["discount"], 120)
        self.assertEqual(result["total"], 1575)

    def test_non_member_pays_full_price(self):
        result = checkout([("mug", 1)])
        self.assertEqual(result["discount"], 0)
        self.assertEqual(result["total"], 1695)


if __name__ == "__main__":
    unittest.main()
