PRICES = {"mug": 1200, "tee": 2500, "poster": 1000}
SHIPPING_CENTS = 495
FREE_SHIPPING_FROM = 5000
BUNDLE_DISCOUNT_CENTS = 300


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = 0
    positive_quantity_skus = set()
    for sku, qty in cart:
        items += PRICES[sku] * qty
        if qty >= 1:
            positive_quantity_skus.add(sku)

    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    discount = BUNDLE_DISCOUNT_CENTS if {"mug", "tee"} <= positive_quantity_skus else 0
    return {
        "items": items,
        "shipping": shipping,
        "discount": discount,
        "total": items + shipping - discount,
    }
