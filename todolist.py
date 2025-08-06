import tkinter as tk
from tkinter import messagebox
import json
import os
TODO_FILE = "gui_todo.json"

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List App")
        self.tasks = []

        self.frame = tk.Frame(root)
        self.frame.pack(padx=10, pady=10)

        self.task_entry = tk.Entry(self.frame, width=40)
        self.task_entry.pack(side=tk.LEFT, padx=(0, 10))

        self.add_button = tk.Button(self.frame, text="Add Task", command=self.add_task)
        self.add_button.pack(side=tk.LEFT)

        self.task_listbox = tk.Listbox(root, width=50, selectmode=tk.SINGLE)
        self.task_listbox.pack(pady=10)

        self.complete_button = tk.Button(root, text="Mark as Completed", command=self.mark_completed)
        self.complete_button.pack()

        self.delete_button = tk.Button(root, text="Delete Task", command=self.delete_task)
        self.delete_button.pack()

        self.load_tasks()

    def add_task(self):
        task_text = self.task_entry.get().strip()
        if task_text:
            self.tasks.append({"task": task_text, "done": False})
            self.update_task_list()
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Input Error", "Please enter a task.")

    def mark_completed(self):
        index = self.task_listbox.curselection()
        if index:
            idx = index[0]
            self.tasks[idx]["done"] = True
            self.update_task_list()
        else:
            messagebox.showwarning("Selection Error", "Please select a task.")

    def delete_task(self):
        index = self.task_listbox.curselection()
        if index:
            del self.tasks[index[0]]
            self.update_task_list()
        else:
            messagebox.showwarning("Selection Error", "Please select a task to delete.")

    def update_task_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            status = "[✓]" if task["done"] else "[ ]"
            self.task_listbox.insert(tk.END, f"{status} {task['task']}")
        self.save_tasks()

    def load_tasks(self):
        if os.path.exists(TODO_FILE):
            with open(TODO_FILE, "r") as f:
                self.tasks = json.load(f)
                self.update_task_list()

    def save_tasks(self):
        with open(TODO_FILE, "w") as f:
            json.dump(self.tasks, f, indent=4)


if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()