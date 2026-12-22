import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))
from library import add, load, save, set_checkout

class LibraryTests(unittest.TestCase):
    def test_checkout_return_and_persistence(self):
        books = {}; add(books, "B1", "Book")
        set_checkout(books, "B1", True)
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "library.json"; save(path, books)
            self.assertTrue(load(path)["B1"]["checked_out"])
        set_checkout(books, "B1", False)
        self.assertFalse(books["B1"]["checked_out"])
    def test_invalid_transition(self):
        with self.assertRaises(ValueError): set_checkout({}, "missing", True)
        with self.assertRaises(ValueError): add({"B1": {}}, "B1", "Duplicate")

if __name__ == "__main__": unittest.main()
