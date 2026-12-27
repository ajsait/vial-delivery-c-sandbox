import json


def save_order(order, path):
    """Append one order, as returned by checkout, to path as a line of JSON."""
    line = json.dumps(order) + "\n"
    with open(path, "a", encoding="utf-8") as file:
        file.write(line)
