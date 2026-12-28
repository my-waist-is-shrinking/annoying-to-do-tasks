from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime
from typing import Any
from uuid import uuid4

from config.defaults import DATE_FORMAT

@dataclass
class Task:
    id: str
    title: str
    details: str
    scheduled_at: str
    done: bool = False

    @classmethod
    def create(cls, title: str, details: str, scheduled_at: str) -> Task:
        cleaned_title = title.strip()
        if not cleaned_title:
            raise ValueError("Task title cannot be empty.")

        cleaned_time = scheduled_at.strip()
        datetime.strptime(cleaned_time, DATE_FORMAT)

        return cls(
            id=str(uuid4())[:8],
            title=cleaned_title,
            details=details.strip(),
            scheduled_at=cleaned_time,
            done=False,
        )

    def is_due(self, now: datetime | None = None) -> bool:
        if self.done:
            return False

        current = now or datetime.now()
        due_time = datetime.strptime(self.scheduled_at, DATE_FORMAT)
        return current >= due_time

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Task:
        return cls(**data)
        