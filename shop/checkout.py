PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
MEMBER_DISCOUNT_PERCENT = 15
MEMBER_DISCOUNT_FROM = 2000


def checkout(cart, member=False):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    eligible = member and items >= MEMBER_DISCOUNT_FROM
    discount = items * MEMBER_DISCOUNT_PERCENT // 100 if eligible else 0
    return {"items": items, "shipping": shipping, "discount": discount, "total": items + shipping - discount}
