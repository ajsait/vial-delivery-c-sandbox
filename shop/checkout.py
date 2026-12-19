PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
BUNDLE_SKUS = ("mug", "tee")
BUNDLE_DISCOUNT_CENTS = 300


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    has_bundle = all(
        sum(qty for sku, qty in cart if sku == bundle_sku) >= 1
        for bundle_sku in BUNDLE_SKUS
    )
    discount = BUNDLE_DISCOUNT_CENTS if has_bundle else 0
    return {
        "items": items,
        "shipping": shipping,
        "discount": discount,
        "total": items + shipping - discount,
    }
