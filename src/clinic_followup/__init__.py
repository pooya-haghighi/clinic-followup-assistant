"""Clinic follow-up assistant — a labelled, simulated demo.

Fake data only. This package schedules follow-up check-ins, prioritises
the work queue, renders an English or Persian check-in message, and flags replies
containing clinic-configured alert keywords for human review. It makes
no diagnosis and gives no medical advice.
"""

from .alerts import (
    DEFAULT_RULES,
    AlertMatch,
    AlertRule,
    classify_reply,
    detect_alerts,
    normalize_fa,
)
from .messages import SUPPORTED_LANGUAGES, render_checkin_message
from .schedule import (
    FollowUpTask,
    build_followup_schedule,
    complete_task,
    prioritize_tasks,
    summarize_tasks,
)

__version__ = "0.2.0"

__all__ = [
    "DEFAULT_RULES",
    "SUPPORTED_LANGUAGES",
    "AlertMatch",
    "AlertRule",
    "FollowUpTask",
    "build_followup_schedule",
    "classify_reply",
    "complete_task",
    "detect_alerts",
    "normalize_fa",
    "prioritize_tasks",
    "render_checkin_message",
    "summarize_tasks",
]
