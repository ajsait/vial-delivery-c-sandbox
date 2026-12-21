PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    return {"items": items, "shipping": shipping, "total": items + shipping}


def member_checkout(cart):
    """checkout() for members: 10% off the products, never the shipping."""
    r = checkout(cart)
    discount = r["items"] // 10
    return dict(r, discount=discount, total=r["total"] - discount)
