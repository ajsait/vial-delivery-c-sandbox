PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
BUNDLE_SKUS = ("mug", "tee")
BUNDLE_DISCOUNT_CENTS = 300


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents.

    ``items`` is the product subtotal before any discount; shipping is decided
    on it. A cart holding at least one mug and at least one tee gets
    ``BUNDLE_DISCOUNT_CENTS`` off once.
    """
    cart = list(cart)
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    present = {sku for sku, qty in cart if qty >= 1}
    discount = BUNDLE_DISCOUNT_CENTS if all(s in present for s in BUNDLE_SKUS) else 0
    return {
        "items": items,
        "shipping": shipping,
        "discount": discount,
        "total": items + shipping - discount,
    }
