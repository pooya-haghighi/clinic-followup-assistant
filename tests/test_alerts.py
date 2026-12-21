import unittest

from clinic_followup.alerts import (
    AlertRule,
    classify_reply,
    detect_alerts,
    normalize_fa,
)


class NormalizeTests(unittest.TestCase):
    def test_arabic_letters_and_zwnj(self):
        self.assertEqual(normalize_fa("خونريزي‌ شديد"), "خونریزی شدید")

    def test_collapses_whitespace_and_lowercases(self):
        self.assertEqual(normalize_fa("  Fever   HIGH "), "fever high")


class DetectTests(unittest.TestCase):
    def test_urgent_keyword_detected(self):
        matches = detect_alerts("از دیشب خونریزی شدید دارم")
        self.assertEqual([(m.keyword, m.level) for m in matches], [("خونریزی شدید", "urgent")])

    def test_arabic_spelling_still_matches(self):
        matches = detect_alerts("خونريزي شديد دارم")
        self.assertEqual(len(matches), 1)

    def test_urgent_sorted_before_review(self):
        matches = detect_alerts("تب بالا دارم و درد شدید هم هست")
        self.assertEqual([m.level for m in matches], ["urgent", "review"])

    def test_no_duplicate_matches(self):
        matches = detect_alerts("تب بالا، تب بالا")
        self.assertEqual(len(matches), 1)

    def test_routine_reply_has_no_alerts(self):
        self.assertEqual(detect_alerts("امروز بهترم، ممنون"), ())

    def test_empty_text_has_no_alerts(self):
        self.assertEqual(detect_alerts("   "), ())

    def test_custom_rules_replace_defaults(self):
        rules = (AlertRule("سرگیجه", "review"),)
        self.assertEqual(len(detect_alerts("سرگیجه دارم", rules)), 1)
        self.assertEqual(detect_alerts("تب بالا دارم", rules), ())

    def test_invalid_rule_level_rejected(self):
        with self.assertRaises(ValueError):
            AlertRule("چیزی", "critical")

    def test_empty_rule_keyword_rejected(self):
        with self.assertRaises(ValueError):
            AlertRule("  ", "review")


class ClassifyTests(unittest.TestCase):
    def test_urgent_reply(self):
        self.assertEqual(classify_reply("تنگی نفس دارم"), "urgent_review")

    def test_review_reply(self):
        self.assertEqual(classify_reply("درد شدید دارم"), "review")

    def test_routine_reply(self):
        self.assertEqual(classify_reply("همه‌چیز خوب است"), "routine")


if __name__ == "__main__":
    unittest.main()
