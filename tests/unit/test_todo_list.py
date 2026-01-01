"""Unit tests for TodoList service."""

import unittest
from src.todo import TodoList


class TestTodoList(unittest.TestCase):
    """Tests for TodoList class."""

    def test_empty_todo_list(self) -> None:
        """Test that a new TodoList has no tasks."""
        todo_list = TodoList()
        self.assertEqual(todo_list.tasks, [])

    def test_add_task_with_description(self) -> None:
        """Test adding a task with a description."""
        todo_list = TodoList()
        task = todo_list.add_task("Buy milk", "For breakfast")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Buy milk")
        self.assertEqual(task.description, "For breakfast")
        self.assertEqual(task.completed, False)

    def test_add_task_without_description(self) -> None:
        """Test adding a task without a description."""
        todo_list = TodoList()
        task = todo_list.add_task("Call mom")
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "Call mom")
        self.assertEqual(task.description, "")
        self.assertEqual(task.completed, False)

    def test_add_task_auto_increments_id(self) -> None:
        """Test that task IDs auto-increment starting from 1."""
        todo_list = TodoList()
        task1 = todo_list.add_task("Task 1")
        task2 = todo_list.add_task("Task 2")
        task3 = todo_list.add_task("Task 3")
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)
        self.assertEqual(task3.id, 3)

    def test_add_task_id_not_reused_after_delete(self) -> None:
        """Test that deleted task IDs are not reused."""
        todo_list = TodoList()
        todo_list.add_task("Task 1")
        todo_list.add_task("Task 2")
        todo_list.delete_task(1)
        task = todo_list.add_task("Task 3")
        self.assertEqual(task.id, 3)  # Not 1

    def test_get_task_by_id_found(self) -> None:
        """Test finding a task by existing ID."""
        todo_list = TodoList()
        todo_list.add_task("Task 1")
        todo_list.add_task("Task 2")
        task = todo_list.get_task_by_id(2)
        self.assertIsNotNone(task)
        self.assertEqual(task.id, 2)
        self.assertEqual(task.title, "Task 2")

    def test_get_task_by_id_not_found(self) -> None:
        """Test that get_task_by_id returns None for non-existent ID."""
        todo_list = TodoList()
        todo_list.add_task("Task 1")
        task = todo_list.get_task_by_id(99)
        self.assertIsNone(task)

    def test_get_all_tasks_sorted_by_id(self) -> None:
        """Test that get_all_tasks returns tasks sorted by ID."""
        todo_list = TodoList()
        todo_list.add_task("Third")
        todo_list.add_task("First")
        todo_list.add_task("Second")
        tasks = todo_list.tasks
        self.assertEqual(len(tasks), 3)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)
        self.assertEqual(tasks[2].id, 3)

    def test_add_task_empty_title_raises_error(self) -> None:
        """Test that adding a task with empty title raises ValueError."""
        todo_list = TodoList()
        with self.assertRaises(ValueError) as cm:
            todo_list.add_task("")
        self.assertIn("Title cannot be empty", str(cm.exception))

    def test_add_task_whitespace_only_title_raises_error(self) -> None:
        """Test that adding a task with whitespace-only title raises ValueError."""
        todo_list = TodoList()
        with self.assertRaises(ValueError) as cm:
            todo_list.add_task("   ")
        self.assertIn("Title cannot be empty", str(cm.exception))

    def test_add_task_trims_title_whitespace(self) -> None:
        """Test that title whitespace is trimmed."""
        todo_list = TodoList()
        task = todo_list.add_task("  Buy milk  ")
        self.assertEqual(task.title, "Buy milk")

    def test_update_task_title_and_description(self) -> None:
        """Test updating both title and description."""
        todo_list = TodoList()
        todo_list.add_task("Old title", "Old description")
        updated = todo_list.update_task(1, "New title", "New description")
        self.assertEqual(updated.title, "New title")
        self.assertEqual(updated.description, "New description")

    def test_update_task_title_only(self) -> None:
        """Test updating only the title keeps description unchanged."""
        todo_list = TodoList()
        todo_list.add_task("Old title", "Old description")
        updated = todo_list.update_task(1, "New title")
        self.assertEqual(updated.title, "New title")
        self.assertEqual(updated.description, "Old description")

    def test_update_task_empty_title_raises_error(self) -> None:
        """Test that updating with empty title raises ValueError."""
        todo_list = TodoList()
        todo_list.add_task("Valid title")
        with self.assertRaises(ValueError) as cm:
            todo_list.update_task(1, "")
        self.assertIn("Title cannot be empty", str(cm.exception))

    def test_update_task_not_found_raises_error(self) -> None:
        """Test that updating non-existent task raises ValueError."""
        todo_list = TodoList()
        with self.assertRaises(ValueError) as cm:
            todo_list.update_task(99, "New title")
        self.assertIn("Task 99 not found", str(cm.exception))

    def test_toggle_task_incomplete_to_complete(self) -> None:
        """Test toggling incomplete task to complete."""
        todo_list = TodoList()
        todo_list.add_task("Task")
        self.assertEqual(todo_list.tasks[0].completed, False)
        toggled = todo_list.toggle_task(1)
        self.assertEqual(toggled.completed, True)
        self.assertEqual(todo_list.tasks[0].completed, True)

    def test_toggle_task_complete_to_incomplete(self) -> None:
        """Test toggling complete task back to incomplete."""
        todo_list = TodoList()
        todo_list.add_task("Task")
        todo_list.toggle_task(1)  # Complete it
        toggled = todo_list.toggle_task(1)  # Toggle back
        self.assertEqual(toggled.completed, False)

    def test_toggle_task_not_found_raises_error(self) -> None:
        """Test that toggling non-existent task raises ValueError."""
        todo_list = TodoList()
        with self.assertRaises(ValueError) as cm:
            todo_list.toggle_task(99)
        self.assertIn("Task 99 not found", str(cm.exception))

    def test_delete_task_existing(self) -> None:
        """Test deleting an existing task."""
        todo_list = TodoList()
        todo_list.add_task("Task 1")
        todo_list.add_task("Task 2")
        self.assertEqual(len(todo_list.tasks), 2)
        result = todo_list.delete_task(1)
        self.assertEqual(result, True)
        self.assertEqual(len(todo_list.tasks), 1)
        self.assertIsNone(todo_list.get_task_by_id(1))

    def test_delete_task_not_found(self) -> None:
        """Test that deleting non-existent task returns False."""
        todo_list = TodoList()
        todo_list.add_task("Task 1")
        result = todo_list.delete_task(99)
        self.assertEqual(result, False)
        self.assertEqual(len(todo_list.tasks), 1)

    def test_delete_task_preserves_other_ids(self) -> None:
        """Test that deleting a task doesn't re-index remaining tasks."""
        todo_list = TodoList()
        todo_list.add_task("Task 1")
        todo_list.add_task("Task 2")
        todo_list.add_task("Task 3")
        todo_list.delete_task(2)
        tasks = todo_list.tasks
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 3)


if __name__ == "__main__":
    unittest.main()
