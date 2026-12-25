import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class PosterTest(unittest.TestCase):
    def test_poster_price(self):
        self.assertEqual(checkout([("poster", 1)])["items"], 1100)


class GiftWrapTest(unittest.TestCase):
    def test_one_parcel(self):
        from shop.checkout import gift_wrap
        self.assertEqual(gift_wrap([("mug", 1)]), 300)
