import unittest

from clinic_followup import SUPPORTED_LANGUAGES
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

    def test_english_message_contains_name_clinic_and_day(self):
        msg = render_checkin_message("Sara (demo)", "Sample Clinic", 3, language="en")
        self.assertIn("Sara (demo)", msg)
        self.assertIn("Sample Clinic", msg)
        self.assertIn("3 days after your visit", msg)

    def test_english_message_has_direct_contact_safety_line(self):
        msg = render_checkin_message("Sara (demo)", "Sample Clinic", 3, language="en")
        self.assertIn("emergency services", msg)
        self.assertIn("do not wait", msg.lower())

    def test_english_day_one_is_singular(self):
        msg = render_checkin_message("Sara (demo)", "Sample Clinic", 1, language="en")
        self.assertIn("1 day after your visit", msg)
        self.assertNotIn("1 days", msg)

    def test_persian_is_the_default_and_explicit(self):
        default = render_checkin_message("سارا (دمو)", "کلینیک نمونه", 3)
        explicit = render_checkin_message("سارا (دمو)", "کلینیک نمونه", 3, language="fa")
        self.assertEqual(default, explicit)

    def test_locale_tags_and_case_are_normalised(self):
        en = render_checkin_message("Sara (demo)", "Sample Clinic", 2, language=" EN-us ")
        self.assertIn("2 days after your visit", en)
        fa = render_checkin_message("سارا (دمو)", "کلینیک نمونه", 2, language="FA-IR")
        self.assertIn("روز ۲", fa)

    def test_rejects_unsupported_language(self):
        with self.assertRaises(ValueError):
            render_checkin_message("Sara (demo)", "Sample Clinic", 1, language="de")

    def test_rejects_non_string_language(self):
        with self.assertRaises(ValueError):
            render_checkin_message("Sara (demo)", "Sample Clinic", 1, language=None)

    def test_english_still_validates_inputs(self):
        with self.assertRaises(ValueError):
            render_checkin_message("", "Sample Clinic", 1, language="en")
        with self.assertRaises(ValueError):
            render_checkin_message("Sara (demo)", "Sample Clinic", 0, language="en")

    def test_supported_languages_are_en_and_fa(self):
        self.assertEqual(set(SUPPORTED_LANGUAGES), {"en", "fa"})


if __name__ == "__main__":
    unittest.main()
