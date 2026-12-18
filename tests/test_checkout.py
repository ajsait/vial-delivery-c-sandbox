import unittest
from unittest import mock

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
        self.assertEqual(checkout([("tee", 3)], member=True)["discount"], 1125)
        self.assertEqual(checkout([("tee", 3)], member=True)["total"], 6375)

    def test_non_member_gets_no_discount(self):
        self.assertEqual(checkout([("tee", 3)])["discount"], 0)

    def test_discount_applies_at_exactly_2000(self):
        self.assertEqual(checkout([("poster", 2)], member=True)["discount"], 300)

    def test_member_below_2000_pays_full_price(self):
        r = checkout([("mug", 1)], member=True)
        self.assertEqual(r["discount"], 0)
        self.assertEqual(r["total"], checkout([("mug", 1)])["total"])

    def test_discount_rounds_down_to_the_cent(self):
        with mock.patch.dict("shop.checkout.PRICES", {"odd": 2010}):
            self.assertEqual(checkout([("odd", 1)], member=True)["discount"], 301)
