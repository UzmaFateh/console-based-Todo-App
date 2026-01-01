"""Unit tests for Task dataclass."""

import unittest
from src.models import Task


class TestTask(unittest.TestCase):
    """Tests for Task dataclass creation and attributes."""

    def test_task_creation_with_all_fields(self) -> None:
        """Test creating a task with all fields specified."""
        task = Task(id=1, title="Buy milk", description="For breakfast", completed=False)
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Buy milk")
        self.assertEqual(task.description, "For breakfast")
        self.assertEqual(task.completed, False)

    def test_task_equality(self) -> None:
        """Test that two tasks with same values are equal."""
        task1 = Task(id=1, title="Buy milk", description="For breakfast", completed=False)
        task2 = Task(id=1, title="Buy milk", description="For breakfast", completed=False)
        self.assertEqual(task1, task2)

    def test_task_inequality(self) -> None:
        """Test that two tasks with different values are not equal."""
        task1 = Task(id=1, title="Buy milk", description="For breakfast", completed=False)
        task2 = Task(id=2, title="Buy milk", description="For breakfast", completed=False)
        self.assertNotEqual(task1, task2)

    def test_task_modification(self) -> None:
        """Test that task attributes can be modified."""
        task = Task(id=1, title="Buy milk", description="For breakfast", completed=False)
        task.title = "Buy eggs"
        task.completed = True
        self.assertEqual(task.title, "Buy eggs")
        self.assertEqual(task.completed, True)
        self.assertEqual(task.id, 1)  # ID should not change

    def test_task_with_empty_description(self) -> None:
        """Test creating a task with empty description."""
        task = Task(id=1, title="Test task", description="", completed=False)
        self.assertEqual(task.description, "")


if __name__ == "__main__":
    unittest.main()
