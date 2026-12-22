from shop.checkout import MEMBER_DISCOUNT_PERCENT, checkout


def receipt(cart, member=False):
    r = checkout(cart, member)
    lines = ["Items: %d" % r["items"], "Shipping: %d" % r["shipping"]]
    if member:
        lines.append("Member discount (%d%%): -%d" % (MEMBER_DISCOUNT_PERCENT, r["discount"]))
    lines.append("Total: %d" % r["total"])
    return "\n".join(lines)
