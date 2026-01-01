"""Task data model - pure dataclass for todo items."""

from dataclasses import dataclass


@dataclass
class Task:
    """Represents a todo task with id, title, description, and completion status.

    Attributes:
        id: Unique identifier for the task (positive integer).
        title: Brief description of the task.
        description: Detailed information about the task (can be empty).
        completed: Whether the task has been completed.
    """

    id: int
    title: str
    description: str
    completed: bool
