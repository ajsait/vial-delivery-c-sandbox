import json
import os
import tempfile
import unittest

from shop.checkout import checkout
from shop.orders import save_order


class SaveOrderTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "orders.jsonl")

    def read(self):
        with open(self.path, encoding="utf-8") as f:
            return f.read()

    def test_new_file_holds_one_json_line(self):
        order = checkout([("mug", 1)])
        save_order(order, self.path)
        text = self.read()
        self.assertEqual(text.count("\n"), 1)
        self.assertTrue(text.endswith("\n"))
        self.assertEqual(json.loads(text), order)

    def test_second_order_is_appended(self):
        first, second = checkout([("mug", 1)]), checkout([("tee", 3)])
        save_order(first, self.path)
        before = self.read()
        save_order(second, self.path)
        text = self.read()
        self.assertTrue(text.startswith(before))
        self.assertEqual([json.loads(l) for l in text.splitlines()], [first, second])


if __name__ == "__main__":
    unittest.main()
