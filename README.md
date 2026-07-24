# To-Do List

A simple terminal-based to-do list manager with view, add, and delete functionality.

## What it does

- Shows a menu with four options: View Tasks, Add Task, Delete Task, and Exit
- **View Tasks** — lists all current tasks with numbers
- **Add Task** — adds a new task to the list
- **Delete Task** — shows the current tasks, then removes the one you pick by number
- Handles invalid input gracefully (like entering letters instead of a task number, or picking a number that doesn't exist)
- Runs in a loop so you can keep managing your list until you choose to exit

## How to run it

```bash
python todo.py
```

Follow the menu — enter a number from 1 to 4 to view, add, delete, or exit.

## What I learned building this

- Structuring a program with a separate `show_menu()` function and a `main()` function
- Using `enumerate()` to number list items starting from 1 instead of 0
- Using `try`/`except` to catch invalid input (like non-numeric values) without crashing the program
- Validating index ranges before deleting from a list, to avoid errors
- Using `if __name__ == "__main__":` to control how the script runs