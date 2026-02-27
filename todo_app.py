# To-Do List Application (CLI Version)

tasks = []   # This list will store all tasks


# Function to display menu
def show_menu():
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")


# Function to add task (CREATE)
def add_task():
    title = input("Enter task title: ")
    task = {
        "title": title,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!")


# Function to view tasks (READ)
def view_tasks():
    if not tasks:
        print("No tasks available.")
        return

    print("\nYour Tasks:")
    for index, task in enumerate(tasks):
        status = "✔ Done" if task["completed"] else "✘ Not Done"
        print(f"{index + 1}. {task['title']} - {status}")


# Function to update task (UPDATE)
def update_task():
    view_tasks()
    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to update: ")) - 1

        if 0 <= task_number < len(tasks):
            print("1. Edit Title")
            print("2. Mark as Completed")
            choice = input("Choose option: ")

            if choice == "1":
                new_title = input("Enter new title: ")
                tasks[task_number]["title"] = new_title
                print("Task updated successfully!")

            elif choice == "2":
                tasks[task_number]["completed"] = True
                print("Task marked as completed!")

            else:
                print("Invalid option.")

        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Function to delete task (DELETE)
def delete_task():
    view_tasks()
    if not tasks:
        return

    try:
        task_number = int(input("Enter task number to delete: ")) - 1

        if 0 <= task_number < len(tasks):
            removed = tasks.pop(task_number)
            print(f"Task '{removed['title']}' deleted successfully!")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


# Main program loop
while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
