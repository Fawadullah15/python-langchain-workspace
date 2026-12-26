import json
import os
from datetime import datetime

DATA_FILE = "tasks.json"

class Task:
    def __init__(self, title, description="", due_date=None, completed=False):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.completed = completed
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "title": self.title,
            "description": self.description,
            "due_date": self.due_date,
            "completed": self.completed,
            "created_at": self.created_at
        }

    @staticmethod
    def from_dict(data):
        task = Task(data["title"], data["description"], data["due_date"], data["completed"])
        task.created_at = data["created_at"]
        return task


class TaskManager:
    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                self.tasks = [Task.from_dict(task) for task in data]

    def save_tasks(self):
        with open(DATA_FILE, "w") as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=4)

    def add_task(self, title, description, due_date):
        task = Task(title, description, due_date)
        self.tasks.append(task)
        self.save_tasks()
        print("Task added successfully!\n")

    def view_tasks(self):
        if not self.tasks:
            print("No tasks available.\n")
            return
        for i, task in enumerate(self.tasks, 1):
            status = "✔" if task.completed else "✘"
            print(f"{i}. [{status}] {task.title} (Due: {task.due_date})")
            print(f"   Description: {task.description}")
            print(f"   Created At: {task.created_at}\n")

    def complete_task(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = True
            self.save_tasks()
            print("Task marked as completed!\n")
        else:
            print("Invalid task index.\n")

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            removed = self.tasks.pop(index)
            self.save_tasks()
            print(f"Deleted task: {removed.title}\n")
        else:
            print("Invalid task index.\n")

    def search_tasks(self, keyword):
        results = [task for task in self.tasks if keyword.lower() in task.title.lower()]
        if not results:
            print("No matching tasks found.\n")
            return
        for task in results:
            print(f"- {task.title} (Due: {task.due_date})")


def menu():
    print("""
==== TASK MANAGER ====
1. Add Task
2. View Tasks
3. Complete Task
4. Delete Task
5. Search Tasks
6. Exit
""")


def main():
    manager = TaskManager()

    while True:
        menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Title: ")
            description = input("Description: ")
            due_date = input("Due Date (YYYY-MM-DD): ")
            manager.add_task(title, description, due_date)

        elif choice == "2":
            manager.view_tasks()

        elif choice == "3":
            manager.view_tasks()
            index = int(input("Enter task number to complete: ")) - 1
            manager.complete_task(index)

        elif choice == "4":
            manager.view_tasks()
            index = int(input("Enter task number to delete: ")) - 1
            manager.delete_task(index)

        elif choice == "5":
            keyword = input("Enter keyword to search: ")
            manager.search_tasks(keyword)

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main()
