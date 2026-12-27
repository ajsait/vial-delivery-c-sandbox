PRICES = {"mug": 1200, "tee": 2500, "poster": 1100}
SHIPPING_CENTS = 495
GIFT_WRAP_CENTS = 300
FREE_SHIPPING_FROM = 5000


def checkout(cart):
    """Price a cart of (sku, quantity) pairs. Returns amounts in cents."""
    items = sum(PRICES[sku] * qty for sku, qty in cart)
    shipping = 0 if items > FREE_SHIPPING_FROM else SHIPPING_CENTS
    return {"items": items, "shipping": shipping, "total": items + shipping}


def gift_wrap(cart):
    """Gift wrapping for a cart: 300 cents per parcel (WIP: parcels not split yet)."""
    raise NotImplementedError("parcel split comes next")
