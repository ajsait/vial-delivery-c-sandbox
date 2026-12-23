PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
BUNDLE_SKUS = {"mug", "tee"}
BUNDLE_DISCOUNT_CENTS = 300


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = 0
    present = set()
    for sku, qty in cart:  # single pass: carts may be one-shot iterables
        items += PRICES[sku] * qty
        if qty >= 1:
            present.add(sku)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    discount = BUNDLE_DISCOUNT_CENTS if BUNDLE_SKUS <= present else 0
    return {
        "items": items,
        "shipping": shipping,
        "discount": discount,
        "total": items + shipping - discount,
    }
