"""Integration tests for the complete CLI workflow."""

import unittest
from src.todo import TodoList


class TestCLIWorkflow(unittest.TestCase):
    """Integration tests for the full CLI workflow."""

    def test_full_workflow(self) -> None:
        """Test complete add -> view -> complete -> view -> delete workflow."""
        todo_list = TodoList()

        # Add tasks
        task1 = todo_list.add_task("Buy milk", "For breakfast")
        task2 = todo_list.add_task("Call mom")

        self.assertEqual(len(todo_list.tasks), 2)
        self.assertEqual(task1.id, 1)
        self.assertEqual(task2.id, 2)

        # View tasks
        tasks = todo_list.tasks
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].id, 1)
        self.assertEqual(tasks[1].id, 2)

        # Complete task 1
        todo_list.toggle_task(1)
        self.assertEqual(tasks[0].completed, True)
        self.assertEqual(tasks[1].completed, False)

        # Toggle back
        todo_list.toggle_task(1)
        self.assertEqual(tasks[0].completed, False)

        # Delete task 2
        result = todo_list.delete_task(2)
        self.assertEqual(result, True)
        self.assertEqual(len(todo_list.tasks), 1)
        self.assertIsNone(todo_list.get_task_by_id(2))

        # Remaining task should still have ID 1
        self.assertEqual(tasks[0].id, 1)

    def test_update_workflow(self) -> None:
        """Test add -> update -> view workflow."""
        todo_list = TodoList()

        # Add task
        todo_list.add_task("Buy milk")

        # Update title and description
        todo_list.update_task(1, "Buy groceries", "Milk, eggs, bread")

        task = todo_list.get_task_by_id(1)
        self.assertIsNotNone(task)
        self.assertEqual(task.title, "Buy groceries")
        self.assertEqual(task.description, "Milk, eggs, bread")

    def test_update_title_only(self) -> None:
        """Test that updating title keeps description."""
        todo_list = TodoList()

        # Add task with description
        todo_list.add_task("Old title", "Some description")

        # Update title only
        todo_list.update_task(1, "New title")

        task = todo_list.get_task_by_id(1)
        self.assertIsNotNone(task)
        self.assertEqual(task.title, "New title")
        self.assertEqual(task.description, "Some description")

    def test_error_handling_empty_list(self) -> None:
        """Test error handling on empty list."""
        todo_list = TodoList()

        # Try to get non-existent task
        self.assertIsNone(todo_list.get_task_by_id(1))

        # Try to toggle non-existent task
        with self.assertRaises(ValueError):
            todo_list.toggle_task(1)

        # Try to delete non-existent task
        self.assertEqual(todo_list.delete_task(1), False)


class TestParserIntegration(unittest.TestCase):
    """Integration tests for command parsing with TodoList."""

    def test_add_command_integration(self) -> None:
        """Test add command parsing with TodoList."""
        from src.main import parse_add_command

        todo_list = TodoList()

        # Test add with description
        result = parse_add_command("add Buy milk - desc:For breakfast")
        self.assertEqual(result, ("Buy milk", "For breakfast"))
        task = todo_list.add_task(*result)
        self.assertEqual(task.title, "Buy milk")
        self.assertEqual(task.description, "For breakfast")

        # Test add without description
        result = parse_add_command("add Call mom")
        self.assertEqual(result, ("Call mom", ""))
        task = todo_list.add_task(*result)
        self.assertEqual(task.title, "Call mom")
        self.assertEqual(task.description, "")

        # Test add with empty title
        result = parse_add_command("add")
        self.assertIsNone(result)

    def test_view_command_integration(self) -> None:
        """Test view command parsing."""
        from src.main import parse_view_command

        self.assertTrue(parse_view_command("list"))
        self.assertTrue(parse_view_command("LIST"))
        self.assertTrue(parse_view_command("view"))
        self.assertTrue(parse_view_command("VIEW"))
        self.assertFalse(parse_view_command("add task"))

    def test_complete_command_integration(self) -> None:
        """Test complete command parsing."""
        from src.main import parse_complete_command

        self.assertEqual(parse_complete_command("complete 1"), 1)
        self.assertEqual(parse_complete_command("COMPLETE 1"), 1)
        self.assertEqual(parse_complete_command("toggle 1"), 1)
        self.assertEqual(parse_complete_command("TOGGLE 1"), 1)
        self.assertIsNone(parse_complete_command("complete abc"))
        self.assertIsNone(parse_complete_command("complete -1"))
        self.assertIsNone(parse_complete_command("complete"))

    def test_delete_command_integration(self) -> None:
        """Test delete command parsing."""
        from src.main import parse_delete_command

        self.assertEqual(parse_delete_command("delete 1"), 1)
        self.assertEqual(parse_delete_command("DELETE 1"), 1)
        self.assertIsNone(parse_delete_command("delete abc"))
        self.assertIsNone(parse_delete_command("delete"))

    def test_exit_command_integration(self) -> None:
        """Test exit command parsing."""
        from src.main import parse_exit_command

        self.assertTrue(parse_exit_command("exit"))
        self.assertTrue(parse_exit_command("EXIT"))
        self.assertTrue(parse_exit_command("quit"))
        self.assertTrue(parse_exit_command("QUIT"))
        self.assertFalse(parse_exit_command("exitnow"))

    def test_help_command_integration(self) -> None:
        """Test help command parsing."""
        from src.main import parse_help_command

        self.assertTrue(parse_help_command("help"))
        self.assertTrue(parse_help_command("HELP"))
        self.assertFalse(parse_help_command("help me"))


class TestFormatOutput(unittest.TestCase):
    """Tests for output formatting."""

    def test_format_empty_list(self) -> None:
        """Test formatting empty task list."""
        from src.main import format_task_list

        result = format_task_list([])
        self.assertEqual(result, "No tasks yet.")

    def test_format_single_task_no_description(self) -> None:
        """Test formatting single task without description."""
        from src.main import format_task_list
        from src.todo import TodoList

        todo_list = TodoList()
        todo_list.add_task("Test task")
        result = format_task_list(todo_list.tasks)
        self.assertIn("[ ] 1. Test task", result)

    def test_format_single_task_with_description(self) -> None:
        """Test formatting single task with description."""
        from src.main import format_task_list
        from src.todo import TodoList

        todo_list = TodoList()
        todo_list.add_task("Test task", "Test description")
        result = format_task_list(todo_list.tasks)
        self.assertIn("[ ] 1. Test task (Test description)", result)

    def test_format_completed_task(self) -> None:
        """Test formatting completed task."""
        from src.main import format_task_list
        from src.todo import TodoList

        todo_list = TodoList()
        todo_list.add_task("Done task")
        todo_list.toggle_task(1)
        result = format_task_list(todo_list.tasks)
        self.assertIn("[x] 1. Done task", result)

    def test_format_multiple_tasks(self) -> None:
        """Test formatting multiple tasks."""
        from src.main import format_task_list
        from src.todo import TodoList

        todo_list = TodoList()
        todo_list.add_task("First task")
        todo_list.add_task("Second task")
        todo_list.add_task("Third task")
        result = format_task_list(todo_list.tasks)
        lines = result.split("\n")
        self.assertEqual(len(lines), 3)
        self.assertIn("[ ] 1. First task", lines[0])
        self.assertIn("[ ] 2. Second task", lines[1])
        self.assertIn("[ ] 3. Third task", lines[2])


if __name__ == "__main__":
    unittest.main()
