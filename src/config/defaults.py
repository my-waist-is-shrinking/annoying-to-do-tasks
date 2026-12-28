from pathlib import Path

APP_TITLE = "Annoying To-Do"
TASKS_FILE = Path("tasks.json")
DATE_FORMAT = "%Y-%m-%d %H:%M"

CHECK_INTERVAL_MS = 10_000
NAG_INTERVAL_MS = 10_000
MAX_ESCALATION_LEVEL = 4