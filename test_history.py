import json
import unittest
import history


class TestHistory(unittest.TestCase):
    def setUp(self):
        history.sort_history.clear()

    # add_to_history
    def test_add_creates_entry(self):
        history.add_to_history(["b", "a"], ["a", "b"])
        self.assertEqual(len(history.sort_history), 1)
        entry = history.sort_history[0]
        self.assertEqual(entry["input"], ["b", "a"])
        self.assertEqual(entry["output"], ["a", "b"])
        self.assertIn("timestamp", entry)

    def test_mutable_default_metadata_not_shared(self):
        history.add_to_history(["a"], ["a"])
        history.add_to_history(["b"], ["b"])
        history.sort_history[0]["metadata"]["x"] = 1
        self.assertNotIn("x", history.sort_history[1]["metadata"])

    def test_max_history_evicts_oldest(self):
        original_max = history.MAX_HISTORY
        history.MAX_HISTORY = 3
        for i in range(4):
            history.add_to_history([str(i)], [str(i)])
        self.assertEqual(len(history.sort_history), 3)
        self.assertEqual(history.sort_history[0]["input"], ["1"])
        history.MAX_HISTORY = original_max

    # get_history
    def test_get_history_returns_copy(self):
        history.add_to_history(["a"], ["a"])
        snapshot = history.get_history()
        snapshot.append({"fake": True})
        self.assertEqual(len(history.sort_history), 1)

    # search_history
    def test_search_finds_match(self):
        history.add_to_history(["apple", "banana"], ["apple", "banana"])
        results = history.search_history("apple")
        self.assertEqual(len(results), 1)

    def test_search_no_duplicates_for_multiple_matches(self):
        history.add_to_history(["apple", "apricot"], ["apple", "apricot"])
        results = history.search_history("ap")
        self.assertEqual(len(results), 1)

    def test_search_no_match(self):
        history.add_to_history(["banana"], ["banana"])
        self.assertEqual(history.search_history("cherry"), [])

    # clear_history
    def test_clear_empties_list(self):
        history.add_to_history(["a"], ["a"])
        history.clear_history()
        self.assertEqual(history.sort_history, [])

    def test_clear_then_add(self):
        history.add_to_history(["a"], ["a"])
        history.clear_history()
        history.add_to_history(["b"], ["b"])
        self.assertEqual(len(history.sort_history), 1)

    # export_history
    def test_export_json(self):
        history.add_to_history(["b", "a"], ["a", "b"])
        data = json.loads(history.export_history("json"))
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]["input"], ["b", "a"])

    def test_export_csv_structure(self):
        history.add_to_history(["b", "a"], ["a", "b"])
        csv_out = history.export_history("csv")
        lines = csv_out.strip().splitlines()
        self.assertEqual(lines[0], "input,output,timestamp")
        self.assertEqual(len(lines), 2)

    def test_export_csv_escapes_commas(self):
        history.add_to_history(["hello, world"], ["hello, world"])
        csv_out = history.export_history("csv")
        # csv module should quote fields containing commas
        self.assertIn('"', csv_out)

    def test_export_defaults_to_json(self):
        history.add_to_history(["a"], ["a"])
        data = json.loads(history.export_history())
        self.assertEqual(len(data), 1)


if __name__ == "__main__":
    unittest.main()
