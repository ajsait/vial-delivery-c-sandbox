import unittest

from shop.checkout import member_checkout


class MemberTest(unittest.TestCase):
    def test_member_discount_excludes_shipping(self):
        r = member_checkout([("mug", 1)])
        self.assertEqual((r["discount"], r["total"]), (120, 1575))

    def test_member_cart_of_5000(self):
        r = member_checkout([("tee", 2)])
        self.assertEqual((r["discount"], r["total"]), (500, 4995))
