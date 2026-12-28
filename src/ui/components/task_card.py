import tkinter as tk

from models.task import Task
from ui import theme

class TaskCard(tk.Frame):
    """A single card widget representing one to-do-task"""

    def __init__(self, parent: tk.Widget, task: Task, on_done, on_delete) -> None:
        super().__init__(parent, bg=theme.CARD_COLOR, padx=12, pady=10)
        self.task = task

        text_frame = tk.Frame(self, bg=theme.CARD_COLOR)
        text_frame.pack(side="left", fill="x", expand=True)

        title_color = theme.MUTED_TEXT if task.done else theme.TEXT_COLOR
        tk.Label(
            text_frame,
            text=task.title,
            bg=theme.CARD_COLOR,
            fg=title_color,
            font=theme.FONT_LABEL,
            anchor="w",
        ).pack(fill="w")

        # Only show the details if the user actually entered details
        if task.details:
            tk.Label(
                text_frame,
                text=task.details,
                bg=theme.CARD_COLOR,
                fg=theme.MUTED_TEXT,
                font=theme.FONT_BODY,
                anchor="w",
                wraplength=260,
                justify="left",
            ).pack(fill="x", pady=(2, 0))

        # Show status + scheduled time at the bottom of the card
        due_text = f"Done • {task.scheduled_at}" if task.done else f"Due: {task.scheduled_at}"
        tk.Label(
            text_frame,
            text=due_text,
            bg=theme.CARD_COLOR,
            fg=theme.MUTED_TEXT,
            font=theme.FONT_BODY,
            anchor="w",
        ).pack(fill="x", pady=(4, 0))

         # Right column: holds the Done and Delete buttons
        btn_frame = tk.Frame(self, bg=theme.CARD_COLOR)
        btn_frame.pack(side="right", padx=(8, 0))

        # Only show the Done button if the task isn't finished yet
        if not task.done:
            tk.Button(
                btn_frame,
                text="Done",
                # Use lambda so on_done isn't called immediately when the card is created
                command=lambda: on_done(task.id),
                bg="#3B82F6",
                fg="white",
                font=theme.FONT_BODY,
                relief="flat",
                padx=8,
                pady=4,
                cursor="hand2",
            ).pack(fill="x", pady=(0, 4))

        # Delete button is always visible so finished tasks can still be removed
        tk.Button(
            btn_frame,
            text="Delete",
            command=lambda: on_delete(task.id),
            bg=theme.ACCENT_COLOR,
            activebackground=theme.ACCENT_HOVER,
            fg="white",
            font=theme.FONT_BODY,
            relief="flat",
            padx=8,
            pady=4,
            cursor="hand2",
        ).pack(fill="x")