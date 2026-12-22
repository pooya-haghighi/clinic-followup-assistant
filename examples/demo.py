"""Simulated demo with fake data only — no real patients.

Run from the repository root:
    PYTHONPATH=src python3 examples/demo.py
"""

from datetime import date

from clinic_followup import (
    build_followup_schedule,
    classify_reply,
    complete_task,
    detect_alerts,
    prioritize_tasks,
    render_checkin_message,
    summarize_tasks,
)

TODAY = date(2026, 12, 23)

print("=== DEMO / شبیه‌سازی — داده‌ها کاملاً ساختگی‌اند ===")

tasks = []
tasks += build_followup_schedule("DEMO-001", date(2026, 12, 20), offsets=(1, 3, 7))
tasks += build_followup_schedule("DEMO-002", date(2026, 12, 18), offsets=(1, 3))
tasks[0] = complete_task(tasks[0], date(2026, 12, 21))

print("\nصف پیگیری (اولویت‌دار):")
for task in prioritize_tasks(tasks, TODAY):
    print(f"  {task.patient_id} | {task.label} | سررسید {task.due_date} | {task.status(TODAY)}")
print("خلاصه:", summarize_tasks(tasks, TODAY))

print("\nپیام پیگیری نمونه (فارسی و انگلیسی):")
print(" ", render_checkin_message("سارا (دمو)", "کلینیک نمونه", 3))
print(" ", render_checkin_message("Sara (demo)", "Sample Clinic", 3, language="en"))

print("\nبررسی پاسخ‌های ساختگی:")
for reply in ("امروز بهترم، ممنون", "درد شدید دارم", "از دیشب خونريزي شديد دارم"):
    print(f"  «{reply}» -> {classify_reply(reply)} | {detect_alerts(reply)}")
