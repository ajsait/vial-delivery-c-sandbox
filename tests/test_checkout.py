import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class MemberTest(unittest.TestCase):
    def test_member_discount(self):
        self.assertEqual(checkout([("tee", 3)], member=True)["discount"], 750)

    def test_member_discount_excludes_shipping(self):
        # Regression: one mug (1200) + shipping (495); 10% off items only.
        result = checkout([("mug", 1)], member=True)
        self.assertEqual(result["shipping"], 495)
        self.assertEqual(result["discount"], 120)
        self.assertEqual(result["total"], 1575)
