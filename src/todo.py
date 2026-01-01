"""TodoList service - manages task operations in memory."""

from src.models import Task


class TodoList:
    """Manages a collection of tasks with CRUD operations.

    All state is held in memory. Task IDs are auto-incremented
    and never reused after deletion.

    Attributes:
        tasks: List of all tasks (sorted by ID).
    """

    def __init__(self) -> None:
        """Initialize an empty todo list with ID counter starting at 1."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    @property
    def tasks(self) -> list[Task]:
        """Return all tasks sorted by ID (oldest first)."""
        return sorted(self._tasks, key=lambda t: t.id)

    def add_task(self, title: str, description: str = "") -> Task:
        """Create and add a new task with auto-incremented ID.

        Args:
            title: Brief description of the task (must not be empty).
            description: Detailed information about the task (default: empty string).

        Returns:
            The newly created Task.

        Raises:
            ValueError: If title is empty after trimming whitespace.
        """
        trimmed_title = title.strip()
        if not trimmed_title:
            raise ValueError("Title cannot be empty.")

        task = Task(
            id=self._next_id,
            title=trimmed_title,
            description=description,
            completed=False,
        )
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_task_by_id(self, task_id: int) -> Task | None:
        """Find a task by its ID.

        Args:
            task_id: The ID to search for (positive integer).

        Returns:
            The Task if found, None otherwise.
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(
        self,
        task_id: int,
        title: str,
        description: str | None = None,
    ) -> Task:
        """Update a task's title and optionally its description.

        Args:
            task_id: The ID of the task to update.
            title: New title for the task (must not be empty).
            description: New description, or None to keep existing.

        Returns:
            The updated Task.

        Raises:
            ValueError: If task_id not found or title is empty.
        """
        trimmed_title = title.strip()
        if not trimmed_title:
            raise ValueError("Title cannot be empty.")

        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task {task_id} not found.")

        task.title = trimmed_title
        if description is not None:
            task.description = description

        return task

    def toggle_task(self, task_id: int) -> Task:
        """Toggle the completed status of a task.

        Args:
            task_id: The ID of the task to toggle.

        Returns:
            The updated Task.

        Raises:
            ValueError: If task_id not found.
        """
        task = self.get_task_by_id(task_id)
        if task is None:
            raise ValueError(f"Task {task_id} not found.")

        task.completed = not task.completed
        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete.

        Returns:
            True if the task was deleted, False if not found.
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        return False
