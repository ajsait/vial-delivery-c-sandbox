import unittest
from unittest.mock import patch

from shop.checkout import PRICES, checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


class MemberTest(unittest.TestCase):
    def test_member_discount(self):
        amounts = checkout([("tee", 3)], member=True)
        self.assertEqual(amounts["discount"], 1125)
        self.assertEqual(amounts["total"], 6375)

    def test_non_member_pays_full_price(self):
        self.assertEqual(checkout([("tee", 3)])["discount"], 0)

    def test_member_discount_at_minimum_subtotal(self):
        amounts = checkout([("poster", 2)], member=True)
        self.assertEqual(amounts["discount"], 300)
        self.assertEqual(amounts["shipping"], 495)
        self.assertEqual(amounts["total"], 2195)

    def test_member_pays_full_price_below_minimum_subtotal(self):
        with patch.dict(PRICES, {"poster": 1999}):
            amounts = checkout([("poster", 1)], member=True)
        self.assertEqual(amounts["discount"], 0)
        self.assertEqual(amounts["total"], 2494)

    def test_member_discount_rounds_down(self):
        with patch.dict(PRICES, {"poster": 2005}):
            amounts = checkout([("poster", 1)], member=True)
        self.assertEqual(amounts["discount"], 300)


if __name__ == "__main__":
    unittest.main()
