"""Unit tests for the doubly circular linked list."""

import unittest

from src.core.doubly_circular_list import DoublyCircularList


class DoublyCircularListTests(unittest.TestCase):
    """Validate main operations and edge cases."""

    def setUp(self) -> None:
        self.list = DoublyCircularList[str]()

    def test_insert_at_start_and_traverse_forward(self) -> None:
        """Test insertion at start and forward traversal."""
        self.list.insert_at_start("B")
        self.list.insert_at_start("A")
        self.assertEqual(self.list.traverse_forward(), ["A", "B"])

    def test_insert_at_end_and_traverse_backward(self) -> None:
        """Test insertion at end and backward traversal."""
        self.list.insert_at_end("A")
        self.list.insert_at_end("B")
        self.list.insert_at_end("C")
        self.assertEqual(self.list.traverse_backward(), ["C", "B", "A"])

    def test_insert_before_and_after(self) -> None:
        """Test insertion before and after specific nodes."""
        self.list.insert_at_end("A")
        self.list.insert_at_end("C")
        self.assertTrue(self.list.insert_after("A", "B"))
        self.assertTrue(self.list.insert_before("A", "Start"))
        self.assertEqual(self.list.traverse_forward(), ["Start", "A", "B", "C"])

    def test_delete_by_value(self) -> None:
        """Test deletion by value."""
        for value in ["A", "B", "C"]:
            self.list.insert_at_end(value)
        self.assertTrue(self.list.delete_by_value("B"))
        self.assertFalse(self.list.search("B"))
        self.assertEqual(self.list.size(), 2)

    def test_delete_first_and_last(self) -> None:
        """Test deletion of first and last nodes."""
        for value in ["A", "B", "C"]:
            self.list.insert_at_end(value)
        self.assertEqual(self.list.delete_first(), "A")
        self.assertEqual(self.list.delete_last(), "C")
        self.assertEqual(self.list.traverse_forward(), ["B"])

    def test_reverse(self) -> None:
        """Test list reversal."""
        for value in ["A", "B", "C"]:
            self.list.insert_at_end(value)
        self.list.reverse()
        self.assertEqual(self.list.traverse_forward(), ["C", "B", "A"])

    def test_clear(self) -> None:
        """Test clearing the entire list."""
        self.list.insert_at_end("A")
        self.list.clear()
        self.assertTrue(self.list.is_empty())
        self.assertEqual(self.list.size(), 0)

    def test_reject_empty_string(self) -> None:
        """Test that empty strings are rejected."""
        with self.assertRaises(ValueError):
            self.list.insert_at_start("  ")


if __name__ == "__main__":
    unittest.main()


if __name__ == "__main__":
    unittest.main()
