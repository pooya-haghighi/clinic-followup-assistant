import unittest
from datetime import date

from clinic_followup.schedule import (
    build_followup_schedule,
    complete_task,
    prioritize_tasks,
    summarize_tasks,
)


class ScheduleTests(unittest.TestCase):
    def test_offsets_become_due_dates(self):
        tasks = build_followup_schedule("DEMO-001", date(2026, 12, 20), offsets=(1, 3, 7))
        self.assertEqual(
            [t.due_date for t in tasks],
            [date(2026, 12, 21), date(2026, 12, 23), date(2026, 12, 27)],
        )
        self.assertEqual(tasks[0].label, "پیگیری روز ۱")

    def test_custom_labels(self):
        tasks = build_followup_schedule(
            "DEMO-001", date(2026, 12, 20), offsets=(2,), labels=("تماس اول",)
        )
        self.assertEqual(tasks[0].label, "تماس اول")

    def test_rejects_empty_patient_id(self):
        with self.assertRaises(ValueError):
            build_followup_schedule("  ", date(2026, 12, 20))

    def test_rejects_non_positive_offset(self):
        with self.assertRaises(ValueError):
            build_followup_schedule("DEMO-001", date(2026, 12, 20), offsets=(0,))

    def test_rejects_duplicate_offsets(self):
        with self.assertRaises(ValueError):
            build_followup_schedule("DEMO-001", date(2026, 12, 20), offsets=(3, 3))

    def test_rejects_mismatched_labels(self):
        with self.assertRaises(ValueError):
            build_followup_schedule(
                "DEMO-001", date(2026, 12, 20), offsets=(1, 3), labels=("فقط یکی",)
            )

    def test_statuses(self):
        tasks = build_followup_schedule("DEMO-001", date(2026, 12, 20), offsets=(1, 3, 7))
        today = date(2026, 12, 23)
        self.assertEqual(tasks[0].status(today), "overdue")
        self.assertEqual(tasks[0].days_overdue(today), 2)
        self.assertEqual(tasks[1].status(today), "due_today")
        self.assertEqual(tasks[2].status(today), "upcoming")
        self.assertEqual(tasks[2].days_overdue(today), 0)

    def test_complete_task_returns_new_task(self):
        task = build_followup_schedule("DEMO-001", date(2026, 12, 20), offsets=(1,))[0]
        done = complete_task(task, date(2026, 12, 21))
        self.assertIsNone(task.completed_on)
        self.assertEqual(done.status(date(2026, 12, 25)), "completed")

    def test_double_completion_rejected(self):
        task = build_followup_schedule("DEMO-001", date(2026, 12, 20), offsets=(1,))[0]
        done = complete_task(task, date(2026, 12, 21))
        with self.assertRaises(ValueError):
            complete_task(done, date(2026, 12, 22))

    def test_prioritize_most_overdue_first_completed_last(self):
        a = build_followup_schedule("DEMO-A", date(2026, 12, 18), offsets=(1,))[0]
        b = build_followup_schedule("DEMO-B", date(2026, 12, 20), offsets=(1,))[0]
        c = build_followup_schedule("DEMO-C", date(2026, 12, 23), offsets=(3,))[0]
        d = complete_task(
            build_followup_schedule("DEMO-D", date(2026, 12, 10), offsets=(1,))[0],
            date(2026, 12, 11),
        )
        ordered = prioritize_tasks([c, d, b, a], date(2026, 12, 23))
        self.assertEqual([t.patient_id for t in ordered], ["DEMO-A", "DEMO-B", "DEMO-C", "DEMO-D"])

    def test_summary_counts(self):
        tasks = build_followup_schedule("DEMO-001", date(2026, 12, 20), offsets=(1, 3, 7))
        tasks = (complete_task(tasks[0], date(2026, 12, 21)),) + tasks[1:]
        self.assertEqual(
            summarize_tasks(tasks, date(2026, 12, 23)),
            {"completed": 1, "overdue": 0, "due_today": 1, "upcoming": 1},
        )


if __name__ == "__main__":
    unittest.main()
