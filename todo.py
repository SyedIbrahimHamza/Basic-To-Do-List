def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Delete Task")
    print("4. Exit")


def main():
    tasks = []
    while True:
        show_menu()
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            if not tasks:
                print("No tasks in the list.")
            else:
                print("\nYour Tasks:")
                for idx, task in enumerate(tasks, start=1):
                    print(f"{idx}. {task}")
        elif choice == "2":
            task = input("Enter the task: ")
            tasks.append(task)
            print("Task added.")
        elif choice == "3":
            if not tasks:
                print("No tasks in the list.")
            else:
                print("\nYour Tasks:")
                for idx, task in enumerate(tasks, start=1):
                    print(f"{idx}. {task}")
                try:
                    task_to_delete = int(input("Enter the task number to delete: "))
                except ValueError:
                    print("Please enter a valid number.")
                    continue
                if 1 <= task_to_delete <= len(tasks):
                    del tasks[task_to_delete - 1]
                    print("Task deleted.")
                else:
                    print("Invalid task number.")
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()