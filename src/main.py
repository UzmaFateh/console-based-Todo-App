"""Console REPL for TodoApp - Interactive todo list manager."""

import sys
from src.models import Task
from src.todo import TodoList


def parse_id(arg: str) -> int | None:
    """Parse a string into a positive integer ID.

    Args:
        arg: String to parse.

    Returns:
        Integer ID if valid, None otherwise.
    """
    try:
        value = int(arg.strip())
        if value > 0:
            return value
        return None
    except ValueError:
        return None


def parse_add_command(input_line: str) -> tuple[str, str] | None:
    """Parse 'add' command.

    Format: add <title> [- desc:<description>]

    Args:
        input_line: Full command line.

    Returns:
        (title, description) tuple or None if invalid.
    """
    prefix = "add "
    if not input_line.lower().startswith(prefix):
        return None

    rest = input_line[len(prefix):]

    # Check for "- desc:" delimiter (case-sensitive)
    desc_marker = " - desc:"
    if desc_marker in rest:
        parts = rest.split(desc_marker, 1)
        title = parts[0].strip()
        description = parts[1].strip()
    else:
        # Also support "-desc:" without space
        alt_marker = "-desc:"
        if alt_marker in rest:
            parts = rest.split(alt_marker, 1)
            title = parts[0].strip()
            description = parts[1].strip()
        else:
            title = rest.strip()
            description = ""

    if not title:
        return None

    return (title, description)


def parse_view_command(input_line: str) -> bool:
    """Parse 'list' or 'view' command (case-insensitive).

    Args:
        input_line: Command line.

    Returns:
        True if matches view/list command.
    """
    stripped = input_line.strip().lower()
    return stripped in ("list", "view")


def parse_complete_command(input_line: str) -> int | None:
    """Parse 'complete' or 'toggle' command.

    Format: complete <ID> or toggle <ID>

    Args:
        input_line: Full command line.

    Returns:
        Task ID or None if invalid.
    """
    # Try "complete <ID>"
    prefix_complete = "complete "
    if input_line.lower().startswith(prefix_complete):
        arg = input_line[len(prefix_complete):].strip()
        return parse_id(arg)

    # Try "toggle <ID>"
    prefix_toggle = "toggle "
    if input_line.lower().startswith(prefix_toggle):
        arg = input_line[len(prefix_toggle):].strip()
        return parse_id(arg)

    return None


def parse_update_command(input_line: str) -> tuple[int, str, str | None] | None:
    """Parse 'update' command.

    Format: update <ID> <title> [- desc:<description>]

    Args:
        input_line: Full command line.

    Returns:
        (ID, title, description_or_None) or None if invalid.
    """
    prefix = "update "
    if not input_line.lower().startswith(prefix):
        return None

    rest = input_line[len(prefix):].strip()
    if not rest:
        return None

    # First token is ID
    parts = rest.split(maxsplit=1)
    task_id_str = parts[0]
    task_id = parse_id(task_id_str)
    if task_id is None:
        return None

    if len(parts) == 1:
        # No title provided
        return None

    rest = parts[1]

    # Check for "- desc:" delimiter
    desc_marker = " - desc:"
    if desc_marker in rest:
        title_parts = rest.split(desc_marker, 1)
        title = title_parts[0].strip()
        description = title_parts[1].strip()
    else:
        # Also support "-desc:" without space
        alt_marker = "-desc:"
        if alt_marker in rest:
            title_parts = rest.split(alt_marker, 1)
            title = title_parts[0].strip()
            description = title_parts[1].strip()
        else:
            title = rest.strip()
            description = None

    if not title:
        return None

    return (task_id, title, description)


def parse_delete_command(input_line: str) -> int | None:
    """Parse 'delete' command.

    Format: delete <ID>

    Args:
        input_line: Full command line.

    Returns:
        Task ID or None if invalid.
    """
    prefix = "delete "
    if not input_line.lower().startswith(prefix):
        return None

    arg = input_line[len(prefix):].strip()
    return parse_id(arg)


def parse_help_command(input_line: str) -> bool:
    """Parse 'help' command.

    Args:
        input_line: Command line.

    Returns:
        True if matches help command.
    """
    return input_line.strip().lower() == "help"


def parse_exit_command(input_line: str) -> bool:
    """Parse 'exit' or 'quit' command.

    Args:
        input_line: Command line.

    Returns:
        True if matches exit/quit command.
    """
    stripped = input_line.strip().lower()
    return stripped in ("exit", "quit")


def format_task_list(tasks: list[Task]) -> str:
    """Format task list for display.

    Args:
        tasks: List of tasks to format.

    Returns:
        Formatted string representation.
    """
    if not tasks:
        return "No tasks yet."

    lines = []
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        if task.description:
            line = f"{status} {task.id}. {task.title} ({task.description})"
        else:
            line = f"{status} {task.id}. {task.title}"
        lines.append(line)

    return "\n".join(lines)


def get_help_text() -> str:
    """Return help text for all commands.

    Returns:
        Formatted help message.
    """
    return """Available commands:
  add <title> [- desc:<description>]  Add a new task
  list | view                       Show all tasks
  complete <ID> | toggle <ID>       Mark task as complete/incomplete
  update <ID> <title> [- desc:<desc>]  Update a task
  delete <ID>                       Delete a task
  help                              Show this help message
  exit | quit                       Exit the application"""


def run_repl(todo_list: TodoList) -> None:
    """Run the interactive REPL loop.

    Args:
        todo_list: TodoList instance to operate on.
    """
    while True:
        try:
            user_input = input("> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()  # New line after Ctrl+C
            break

        if not user_input:
            continue

        # Handle exit/quit
        if parse_exit_command(user_input):
            break

        # Handle help
        if parse_help_command(user_input):
            print(get_help_text())
            continue

        # Handle add
        add_result = parse_add_command(user_input)
        if add_result is not None:
            title, description = add_result
            try:
                task = todo_list.add_task(title, description)
                print(f"Task {task.id} added: {task.title}")
            except ValueError as e:
                print(f"Error: {e}")
            continue

        # Handle view/list
        if parse_view_command(user_input):
            tasks = todo_list.tasks
            print(format_task_list(tasks))
            continue

        # Handle complete/toggle
        complete_id = parse_complete_command(user_input)
        if complete_id is not None:
            try:
                task = todo_list.toggle_task(complete_id)
                status = "complete" if task.completed else "incomplete"
                print(f"Task {task.id} marked as {status}")
            except ValueError as e:
                print(f"Error: {e}")
            continue

        # Handle update
        update_result = parse_update_command(user_input)
        if update_result is not None:
            task_id, title, description = update_result
            try:
                task = todo_list.update_task(task_id, title, description)
                print(f"Task {task.id} updated.")
            except ValueError as e:
                print(f"Error: {e}")
            continue

        # Handle delete
        delete_id = parse_delete_command(user_input)
        if delete_id is not None:
            if todo_list.delete_task(delete_id):
                print(f"Task {delete_id} deleted.")
            else:
                print(f"Error: Task {delete_id} not found.")
            continue

        # Unknown command
        print("Error: Unknown command. Type 'help' for available commands.")


def main() -> int:
    """Entry point for the TodoApp application.

    Returns:
        Exit code (0 for success).
    """
    todo_list = TodoList()
    print("Welcome to TodoApp! Type 'help' for available commands.")
    run_repl(todo_list)
    return 0


if __name__ == "__main__":
    sys.exit(main())
