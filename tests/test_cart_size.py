import unittest

from shop.checkout import cart_size


class CartSizeTest(unittest.TestCase):
    def test_counts_single_items(self):
        self.assertEqual(cart_size([("mug", 2), ("tee", 1)]), 3)
