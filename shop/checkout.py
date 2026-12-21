PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
BUNDLE_SKUS = ("mug", "tee")
BUNDLE_DISCOUNT_CENTS = 300


def _has_bundle(cart):
    """True when every bundle SKU appears with quantity 1 or more."""
    return all(
        any(sku == wanted and qty >= 1 for sku, qty in cart)
        for wanted in BUNDLE_SKUS
    )


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    cart = list(cart)  # read twice below; accept one-shot iterables
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    discount = BUNDLE_DISCOUNT_CENTS if _has_bundle(cart) else 0
    return {
        "items": items,
        "shipping": shipping,
        "discount": discount,
        "total": items + shipping - discount,
    }
