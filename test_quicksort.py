import unittest
from quicksort import quicksort


class TestQuicksort(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(quicksort([]), [])

    def test_single_element(self):
        self.assertEqual(quicksort(["a"]), ["a"])

    def test_sorted(self):
        self.assertEqual(quicksort(["apple", "banana", "cherry"]), ["apple", "banana", "cherry"])

    def test_reverse_sorted(self):
        self.assertEqual(quicksort(["cherry", "banana", "apple"]), ["apple", "banana", "cherry"])

    def test_duplicates(self):
        self.assertEqual(quicksort(["b", "a", "b", "a"]), ["a", "a", "b", "b"])

    def test_all_same(self):
        self.assertEqual(quicksort(["x", "x", "x"]), ["x", "x", "x"])

    def test_case_sensitive(self):
        # uppercase letters sort before lowercase in lexicographic order
        self.assertEqual(quicksort(["banana", "Apple", "cherry"]), ["Apple", "banana", "cherry"])

    def test_large_input(self):
        import random, string
        arr = ["".join(random.choices(string.ascii_lowercase, k=5)) for _ in range(100)]
        self.assertEqual(quicksort(arr), sorted(arr))


if __name__ == "__main__":
    unittest.main()
