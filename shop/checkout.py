PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
BULK_FROM = 3


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    bulk = sum(PRICES[sku] * qty // 10 for sku, qty in cart if qty >= BULK_FROM)
    return {"items": items, "bulk_discount": bulk, "shipping": shipping, "total": items - bulk + shipping}
