PRICES = {
    "mug": 1200,
    "tee": 2500,
    "poster": 1000,
    "cap": 1800,  # €18.00
}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    return {"items": items, "shipping": shipping, "total": items + shipping}
