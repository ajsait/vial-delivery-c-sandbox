import json
import tempfile
import unittest
from pathlib import Path

from shop.checkout import checkout
from shop.orders import save_order


class SaveOrderTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "orders.jsonl"

    def test_saves_order_as_one_json_line(self):
        order = checkout([("mug", 1)])
        save_order(order, self.path)
        text = self.path.read_text(encoding="utf-8")
        self.assertEqual(text.count("\n"), 1)
        self.assertTrue(text.endswith("\n"))
        self.assertEqual(json.loads(text), order)

    def test_appends_after_earlier_orders(self):
        first, second = checkout([("mug", 1)]), checkout([("tee", 3)])
        save_order(first, self.path)
        before = self.path.read_text(encoding="utf-8")
        save_order(second, self.path)
        text = self.path.read_text(encoding="utf-8")
        self.assertTrue(text.startswith(before))
        self.assertEqual([json.loads(line) for line in text.splitlines()], [first, second])


if __name__ == "__main__":
    unittest.main()
