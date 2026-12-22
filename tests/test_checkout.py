import unittest
from unittest import mock

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class MemberTest(unittest.TestCase):
    def test_member_discount(self):
        self.assertEqual(checkout([("tee", 3)], member=True)["discount"], 1125)
        self.assertEqual(checkout([("tee", 3)], member=True)["total"], 6375)
        self.assertEqual(checkout([("tee", 3)])["discount"], 0)

    @mock.patch.dict(PRICES, {"odd": 2004})
    def test_member_discount_rounds_down(self):
        # 2004 * 15% = 300.6, rounded down to 300
        r = checkout([("odd", 1)], member=True)
        self.assertEqual(r["discount"], 300)
        self.assertEqual(r["total"], 2004 + 495 - 300)

    @mock.patch.dict(PRICES, {"almost": 1999})
    def test_member_discount_just_below_threshold(self):
        self.assertEqual(checkout([("almost", 1)], member=True)["discount"], 0)

    def test_member_discount_threshold(self):
        at = checkout([("poster", 2)], member=True)
        self.assertEqual(at["discount"], 300)
        self.assertEqual(at["total"], 2000 + 495 - 300)
        below = checkout([("mug", 1)], member=True)
        self.assertEqual(below["discount"], 0)
        self.assertEqual(below["total"], 1695)
