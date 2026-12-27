import json


def save_order(order, path):
    """Append an order returned by checkout to the file at path, as one line of JSON."""
    line = json.dumps(order) + "\n"
    with open(path, "a", encoding="utf-8") as file:
        file.write(line)
