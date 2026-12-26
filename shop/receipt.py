from shop.checkout import checkout


def receipt(cart, member=False):
    r = checkout(cart, member)
    lines = ["Items: %d" % r["items"], "Shipping: %d" % r["shipping"]]
    if member:
        lines.append("Member discount (10%%): -%d" % r["discount"])
    lines.append("Total: %d" % r["total"])
    return "\n".join(lines)
