import tkinter as tk
from datetime import datetime, timedelta

from config.defaults import DATE_FORMAT
from ui import theme

class TaskForm(tk.Frame):
    def __init__(self, parent: tk.Widget, on_submit) -> None:
        super().__init__(parent, bg=theme.CARD_COLOR, padx=16, pady=16)
        self.on_submit = on_submit

        tk.Label(
            self, text="Task Title", bg=theme.CARD_COLOR,
            fg=theme.TEXT_COLOR, font=theme.FONT_LABEL
        ).pack(anchor="w")
        self.title_entry = tk.Entry(self, font=theme.FONT_BODY, width=42)
        self.title_entry.pack(fill="x", pady=(4, 12))

        tk.Label(
            self, text="Details", bg=theme.CARD_COLOR,
            fg=theme.TEXT_COLOR, font=theme.FONT_LABEL
        ).pack(anchor="w")
        self.details_text = tk.Text(self, font=theme.FONT_BODY, height=3, width=42)
        self.details_text.pack(fill="x", pady=(4, 12))

        tk.Label(
            self, text="When is it due? (YYYY-MM-DD HH:MM)", bg=theme.CARD_COLOR,
            fg=theme.TEXT_COLOR, font=theme.FONT_LABEL
        ).pack(anchor="w")
        self.schedule_entry = tk.Entry(self, font=theme.FONT_BODY, width=42)
        default_time = (datetime.now() + timedelta(minutes=5)).strftime(DATE_FORMAT)
        self.schedule_entry.insert(0, default_time)
        self.schedule_entry.pack(fill="x", pady=(4, 16))

        tk.Button(
            self,
            text="Add Task",
            command=self._handle_submit,
            bg=theme.ACCENT_COLOR,
            activebackground=theme.ACCENT_HOVER,
            fg="white",
            font=theme.FONT_LABEL,
            relief="flat",
            padx=14,
            pady=8,
            cursor="hand2"
        ).pack(anchor="e")

    def _handle_submit(self) -> None:
        title = self.title_entry.get().strip()
        details = self.details_text.get("1.0", "end").strip()
        scheduled_at = self.schedule_entry.get().strip()

        self.on_submit(title, details, scheduled_at)
    
    def clear(self) -> None:
        self.title_entry.delete(0, "end")
        self.details_text.delete("1.0", "end")