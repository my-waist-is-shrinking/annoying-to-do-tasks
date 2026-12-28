import tkinter as tk
from tkinter import messagebox

from config.defaults import APP_TITLE
from models.task import Task
from ui import theme
from ui.components.task_form import TaskForm

class MainWindow(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("460x420")
        self.configure(bg=theme.BG_COLOR, padx=20, pady=20)
        self.resizable(False, False)

        tk.Label(
            self,
            text="Create a Task",
            bg=theme.BG_COLOR,
            fg=theme.TEXT_COLOR,
            font=theme.FONT_TITLE,
        ).pack(anchor="w", pady=(0, 12))

        self.task_form = TaskForm(self, on_submit=self.handle_add_task)
        self.task_form.pack(fill="x")

        self.status_label = tk.Label(
            self, text="", bg=theme.BG_COLOR, fg=theme.MUTED_TEXT, font=theme.FONT_BODY
        )
        self.status_label.pack(anchor="w", pady=(12, 0))

    def handle_add_task(self, title: str, details: str, scheduled_at: str) -> None:
        try:
            task = Task.create(title, details, scheduled_at)
        except ValueError as err:
            messagebox.showerror("Invalid Task", str(err))
            return

        self.task_form.clear()
        self.status_label.config(text=f"Created: {task.title} (due {task.scheduled_at})")
