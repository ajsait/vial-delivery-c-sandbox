import unittest

from shop.checkout import checkout


class CheckoutTest(unittest.TestCase):
    def test_small_cart_pays_shipping(self):
        self.assertEqual(checkout([("mug", 1)])["total"], 1695)

    def test_large_cart_ships_free(self):
        self.assertEqual(checkout([("tee", 3)])["shipping"], 0)


if __name__ == "__main__":
    unittest.main()


class BulkTest(unittest.TestCase):
    def test_bulk_discount(self):
        self.assertEqual(checkout([("mug", 4)])["bulk_discount"], 480)

    def test_exactly_three_gets_bulk_discount(self):
        # Customer report: three mugs were charged 4095 with no discount.
        result = checkout([("mug", 3)])
        self.assertEqual(result["bulk_discount"], 360)
        self.assertEqual(result["total"], 3735)

    def test_two_items_get_no_bulk_discount(self):
        self.assertEqual(checkout([("mug", 2)])["bulk_discount"], 0)
