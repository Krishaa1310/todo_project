import json
from datetime import datetime


class Task:
    def __init__(self, title, due_date, priority):
        self.title = title
        self.due_date = due_date
        self.priority = priority
        self.completed = False

    def to_dict(self):
        return {
            "title": self.title,
            "due_date": self.due_date,
            "priority": self.priority,
            "completed": self.completed
        }


class TodoApp:
    def __init__(self, filename="tasks.json"):
        self.filename = filename
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        try:
            with open(self.filename, "r") as file:
                data = json.load(file)
                for item in data:
                    task = Task(
                        item["title"],
                        item["due_date"],
                        item["priority"]
                    )
                    task.completed = item["completed"]
                    self.tasks.append(task)
        except FileNotFoundError:
            pass

    def save_tasks(self):
        with open(self.filename, "w") as file:
            json.dump([task.to_dict() for task in self.tasks], file, indent=4)

    def add_task(self):
        title = input("Enter task title: ")
        due_date = input("Enter due date (YYYY-MM-DD): ")
        priority = input("Enter priority (High/Medium/Low): ")

        task = Task(title, due_date, priority)
        self.tasks.append(task)
        self.save_tasks()
        print("Task added successfully!")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        for index, task in enumerate(self.tasks):
            status = "✔ Done" if task.completed else "✘ Not Done"
            print(f"{index+1}. {task.title} | Due: {task.due_date} | "
                  f"Priority: {task.priority} | {status}")

    def update_task(self):
        self.view_tasks()
        if not self.tasks:
            return

        try:
            task_number = int(input("Enter task number: ")) - 1
            if 0 <= task_number < len(self.tasks):

                print("1. Edit Title")
                print("2. Mark Completed")
                choice = input("Choose option: ")

                if choice == "1":
                    new_title = input("Enter new title: ")
                    self.tasks[task_number].title = new_title

                elif choice == "2":
                    self.tasks[task_number].completed = True

                self.save_tasks()
                print("Task updated!")

            else:
                print("Invalid task number.")

        except ValueError:
            print("Enter valid number.")

    def delete_task(self):
        self.view_tasks()
        if not self.tasks:
            return

        try:
            task_number = int(input("Enter task number to delete: ")) - 1
            if 0 <= task_number < len(self.tasks):
                self.tasks.pop(task_number)
                self.save_tasks()
                print("Task deleted!")
            else:
                print("Invalid task number.")

        except ValueError:
            print("Enter valid number.")

    def run(self):
        while True:
            print("\n===== TO-DO MENU =====")
            print("1. Add Task")
            print("2. View Tasks")
            print("3. Update Task")
            print("4. Delete Task")
            print("5. Exit")

            choice = input("Enter choice: ")

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                print("Goodbye!")
                break
            else:
                print("Invalid choice.")


if __name__ == "__main__":
    app = TodoApp()
    app.run()
