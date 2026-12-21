import unittest

from clinic_followup.messages import render_checkin_message


class MessageTests(unittest.TestCase):
    def test_message_contains_name_clinic_and_day(self):
        msg = render_checkin_message("سارا (دمو)", "کلینیک نمونه", 3)
        self.assertIn("سارا (دمو)", msg)
        self.assertIn("کلینیک نمونه", msg)
        self.assertIn("روز ۳", msg)

    def test_message_has_direct_contact_safety_line(self):
        msg = render_checkin_message("سارا (دمو)", "کلینیک نمونه", 1)
        self.assertIn("اورژانس", msg)

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            render_checkin_message("", "کلینیک نمونه", 1)

    def test_rejects_empty_clinic(self):
        with self.assertRaises(ValueError):
            render_checkin_message("سارا (دمو)", " ", 1)

    def test_rejects_non_positive_day(self):
        with self.assertRaises(ValueError):
            render_checkin_message("سارا (دمو)", "کلینیک نمونه", 0)


if __name__ == "__main__":
    unittest.main()
