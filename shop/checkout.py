PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
MEMBER_DISCOUNT_PERCENT = 10


def checkout(cart, member=False):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents.

    Members get MEMBER_DISCOUNT_PERCENT off the items (rounded down to a whole
    cent); shipping is never discounted. Only member results carry a discount.
    """
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    result = {"items": items, "shipping": shipping, "total": items + shipping}
    if member:
        discount = items * MEMBER_DISCOUNT_PERCENT // 100
        result["discount"] = discount
        result["total"] -= discount
    return result
