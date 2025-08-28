import json
import os
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, ttk

class ToDoList:
    def __init__(self, filename="todo_list.json"):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        """Load tasks from a JSON file."""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r') as file:
                    return json.load(file)
            return []
        except json.JSONDecodeError:
            print("Error loading tasks. Starting with an empty list.")
            return []

    def save_tasks(self):
        """Save tasks to a JSON file."""
        try:
            with open(self.filename, 'w') as file:
                json.dump(self.tasks, file, indent=4)
        except Exception as e:
            print(f"Error saving tasks: {e}")

    def add_task(self, description, category="General", priority="Medium", due_date=None):
        """Add a new task to the list."""
        try:
            task = {
                "id": len(self.tasks) + 1,
                "description": description,
                "category": category,
                "priority": priority,
                "due_date": due_date,
                "completed": False,
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            self.tasks.append(task)
            self.save_tasks()
            return f"Task added: {description}"
        except Exception as e:
            return f"Error adding task: {e}"

    def view_tasks(self):
        """Return all tasks as a formatted string."""
        if not self.tasks:
            return "No tasks found."
        output = ""
        for task in self.tasks:
            status = "Completed" if task["completed"] else "Pending"
            due = task["due_date"] if task["due_date"] else "No due date"
            output += (f"ID: {task['id']} | {task['description']} | Category: {task['category']} | "
                      f"Priority: {task['priority']} | Due: {due} | Status: {status}\n")
        return output

    def update_task(self, task_id, description=None, category=None, priority=None, due_date=None):
        """Update a task's details."""
        try:
            for task in self.tasks:
                if task["id"] == task_id:
                    if description:
                        task["description"] = description
                    if category:
                        task["category"] = category
                    if priority:
                        task["priority"] = priority
                    if due_date:
                        task["due_date"] = due_date
                    self.save_tasks()
                    return f"Task {task_id} updated."
            return f"Task {task_id} not found."
        except Exception as e:
            return f"Error updating task: {e}"

    def mark_complete(self, task_id):
        """Mark a task as completed."""
        try:
            for task in self.tasks:
                if task["id"] == task_id:
                    task["completed"] = True
                    self.save_tasks()
                    return f"Task {task_id} marked as completed."
            return f"Task {task_id} not found."
        except Exception as e:
            return f"Error marking task: {e}"

    def delete_task(self, task_id):
        """Delete a task from the list."""
        try:
            for task in self.tasks:
                if task["id"] == task_id:
                    self.tasks.remove(task)
                    self.save_tasks()
                    return f"Task {task_id} deleted."
            return f"Task {task_id} not found."
        except Exception as e:
            return f"Error deleting task: {e}"

class ToDoGUI:
    def __init__(self, root):
        self.todo = ToDoList()
        self.root = root
        self.root.title("To-Do List Application")
        self.root.geometry("600x400")

        # Task input fields
        tk.Label(root, text="Description:").grid(row=0, column=0, padx=5, pady=5)
        self.desc_entry = tk.Entry(root, width=30)
        self.desc_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(root, text="Category:").grid(row=1, column=0, padx=5, pady=5)
        self.category_entry = tk.Entry(root, width=30)
        self.category_entry.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(root, text="Priority:").grid(row=2, column=0, padx=5, pady=5)
        self.priority_combo = ttk.Combobox(root, values=["Low", "Medium", "High"], width=27)
        self.priority_combo.set("Medium")
        self.priority_combo.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(root, text="Due Date (YYYY-MM-DD):").grid(row=3, column=0, padx=5, pady=5)
        self.due_entry = tk.Entry(root, width=30)
        self.due_entry.grid(row=3, column=1, padx=5, pady=5)

        # Buttons
        tk.Button(root, text="Add Task", command=self.add_task).grid(row=4, column=0, columnspan=2, pady=5)
        tk.Button(root, text="View Tasks", command=self.view_tasks).grid(row=5, column=0, columnspan=2, pady=5)
        tk.Button(root, text="Mark Complete", command=self.mark_complete).grid(row=6, column=0, columnspan=2, pady=5)
        tk.Button(root, text="Delete Task", command=self.delete_task).grid(row=7, column=0, columnspan=2, pady=5)

        # Task display
        self.task_display = tk.Text(root, height=10, width=50)
        self.task_display.grid(row=8, column=0, columnspan=2, padx=5, pady=5)

        tk.Label(root, text="Task ID for Update/Delete:").grid(row=9, column=0, padx=5, pady=5)
        self.id_entry = tk.Entry(root, width=10)
        self.id_entry.grid(row=9, column=1, padx=5, pady=5)

    def add_task(self):
        desc = self.desc_entry.get()
        category = self.category_entry.get() or "General"
        priority = self.priority_combo.get()
        due_date = self.due_entry.get() or None
        if not desc:
            messagebox.showerror("Error", "Description is required.")
            return
        message = self.todo.add_task(desc, category, priority, due_date)
        messagebox.showinfo("Success", message)
        self.clear_entries()

    def view_tasks(self):
        self.task_display.delete(1.0, tk.END)
        self.task_display.insert(tk.END, self.todo.view_tasks())

    def mark_complete(self):
        try:
            task_id = int(self.id_entry.get())
            message = self.todo.mark_complete(task_id)
            messagebox.showinfo("Success", message)
            self.view_tasks()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid Task ID.")

    def delete_task(self):
        try:
            task_id = int(self.id_entry.get())
            message = self.todo.delete_task(task_id)
            messagebox.showinfo("Success", message)
            self.view_tasks()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid Task ID.")

    def clear_entries(self):
        self.desc_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.due_entry.delete(0, tk.END)
        self.priority_combo.set("Medium")

def command_line_interface():
    todo = ToDoList()
    while True:
        print("\nTo-Do List Application (Command Line)")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Mark Task as Complete")
        print("5. Delete Task")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        try:
            if choice == "1":
                description = input("Enter task description: ")
                if not description:
                    print("Description is required.")
                    continue
                category = input("Enter category (press Enter for General): ") or "General"
                priority = input("Enter priority (Low/Medium/High, press Enter for Medium): ") or "Medium"
                due_date = input("Enter due date (YYYY-MM-DD, optional): ") or None
                print(todo.add_task(description, category, priority, due_date))

            elif choice == "2":
                print(todo.view_tasks())

            elif choice == "3":
                task_id = int(input("Enter task ID to update: "))
                description = input("Enter new description (press Enter to skip): ") or None
                category = input("Enter new category (press Enter to skip): ") or None
                priority = input("Enter new priority (Low/Medium/High, press Enter to skip): ") or None
                due_date = input("Enter new due date (YYYY-MM-DD, press Enter to skip): ") or None
                print(todo.update_task(task_id, description, category, priority, due_date))

            elif choice == "4":
                task_id = int(input("Enter task ID to mark as complete: "))
                print(todo.mark_complete(task_id))

            elif choice == "5":
                task_id = int(input("Enter task ID to delete: "))
                print(todo.delete_task(task_id))

            elif choice == "6":
                print("Exiting application.")
                break

            else:
                print("Invalid choice. Please try again.")
        except ValueError as e:
            print(f"Error: Please enter a valid number for Task ID.")

def main():
    print("Choose interface: 1 for GUI, 2 for Command Line")
    choice = input("Enter 1 or 2: ")
    if choice == "1":
        root = tk.Tk()
        app = ToDoGUI(root)
        root.mainloop()
    elif choice == "2":
        command_line_interface()
    else:
        print("Invalid choice. Starting command-line interface.")
        command_line_interface()

if __name__ == "__main__":
    main()
