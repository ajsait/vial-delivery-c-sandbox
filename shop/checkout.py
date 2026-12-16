PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000


def checkout(cart, member=False):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    discount = items // 10 if member else 0
    result = {"items": items, "shipping": shipping, "total": items + shipping - discount}
    if member:
        result["discount"] = discount
    return result
