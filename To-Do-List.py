# Simple To-Do List Application in Python

# List to store tasks
tasks = []

def show_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Mark Task as Done")
    print("4. Delete Task")
    print("5. Exit")

def view_tasks():
    if len(tasks) == 0:
        print("\nNo tasks in your To-Do List!")
    else:
        print("\nYour Tasks:")
        for i, task in enumerate(tasks, start=1):
            status = "✓ Done" if task["done"] else "✗ Not Done"
            print(f"{i}. {task['title']} [{status}]")

def add_task():
    title = input("\nEnter task: ")
    tasks.append({"title": title, "done": False})
    print("Task added successfully!")

def mark_done():
    view_tasks()
    if len(tasks) > 0:
        try:
            task_no = int(input("\nEnter task number to mark as done: "))
            if 1 <= task_no <= len(tasks):
                tasks[task_no - 1]["done"] = True
                print("Task marked as done!")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number.")

def delete_task():
    view_tasks()
    if len(tasks) > 0:
        try:
            task_no = int(input("\nEnter task number to delete: "))
            if 1 <= task_no <= len(tasks):
                deleted = tasks.pop(task_no - 1)
                print(f"Deleted task: {deleted['title']}")
            else:
                print("Invalid task number!")
        except ValueError:
            print("Please enter a valid number.")

# Main program loop
while True:
    show_menu()
    choice = input("\nEnter your choice: ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        mark_done()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting To-Do List. Goodbye!")
        break
    else:
        print("Invalid choice! Please select a valid option.")