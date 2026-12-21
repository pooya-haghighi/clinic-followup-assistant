"""Follow-up scheduling for the simulated clinic demo.

Pure date logic: given a start date (for example a procedure or visit
date) and day offsets, build the check-in tasks and report which ones
are overdue, due today, upcoming, or completed.
"""

from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import date, timedelta
from typing import Iterable, Optional, Sequence, Tuple

_FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def _fa_number(value: int) -> str:
    return str(value).translate(_FA_DIGITS)


@dataclass(frozen=True)
class FollowUpTask:
    patient_id: str
    label: str
    offset_days: int
    due_date: date
    completed_on: Optional[date] = None

    def status(self, today: date) -> str:
        if self.completed_on is not None:
            return "completed"
        if self.due_date < today:
            return "overdue"
        if self.due_date == today:
            return "due_today"
        return "upcoming"

    def days_overdue(self, today: date) -> int:
        if self.completed_on is not None:
            return 0
        return max(0, (today - self.due_date).days)


def build_followup_schedule(
    patient_id: str,
    start_date: date,
    offsets: Sequence[int] = (1, 3, 7),
    labels: Optional[Sequence[str]] = None,
) -> Tuple[FollowUpTask, ...]:
    """Build check-in tasks at ``start_date + offset`` for each offset."""
    patient_id = patient_id.strip()
    if not patient_id:
        raise ValueError("patient_id must not be empty")
    offsets = tuple(offsets)
    if not offsets:
        raise ValueError("at least one offset is required")
    if any(not isinstance(o, int) or isinstance(o, bool) or o <= 0 for o in offsets):
        raise ValueError("offsets must be positive whole days")
    if len(set(offsets)) != len(offsets):
        raise ValueError("offsets must not repeat")
    if labels is not None and len(labels) != len(offsets):
        raise ValueError("labels must match offsets in length")

    paired = sorted(
        zip(offsets, labels) if labels is not None else ((o, None) for o in offsets)
    )
    tasks = []
    for offset, label in paired:
        if label is None:
            label = f"پیگیری روز {_fa_number(offset)}"
        tasks.append(
            FollowUpTask(
                patient_id=patient_id,
                label=label,
                offset_days=offset,
                due_date=start_date + timedelta(days=offset),
            )
        )
    return tuple(tasks)


def complete_task(task: FollowUpTask, on: date) -> FollowUpTask:
    """Return a completed copy of ``task``; the original is unchanged."""
    if task.completed_on is not None:
        raise ValueError("task is already completed")
    return replace(task, completed_on=on)


def prioritize_tasks(
    tasks: Iterable[FollowUpTask], today: date
) -> Tuple[FollowUpTask, ...]:
    """Most overdue first, then due today, upcoming, completed last."""
    rank = {"overdue": 0, "due_today": 1, "upcoming": 2, "completed": 3}
    return tuple(
        sorted(
            tasks,
            key=lambda t: (rank[t.status(today)], -t.days_overdue(today), t.due_date),
        )
    )


def summarize_tasks(tasks: Iterable[FollowUpTask], today: date) -> dict:
    counts = {"completed": 0, "overdue": 0, "due_today": 0, "upcoming": 0}
    for task in tasks:
        counts[task.status(today)] += 1
    return counts
