# Clinic Follow-up Assistant (simulated demo)

[README فارسی](README.fa.md)

> ⚠️ **This is a labelled simulation.** All data is fake; there is no real
> patient data anywhere in this project. It makes no diagnosis and gives
> no medical advice. It only demonstrates follow-up scheduling logic and
> keyword flagging of replies for human review. The default alert
> keywords are illustrative examples — a real clinic must define and
> approve its own list with its own medical staff.

A dependency-free Python library (standard library only) for post-visit
patient follow-up logic, usable by a clinic in any country:

- **Follow-up scheduling:** build check-in tasks from a visit date and day
  offsets (e.g. days 1, 3, 7); each task is overdue, due today, upcoming,
  or completed.
- **Prioritised queue:** the most overdue task comes first so nothing is
  missed.
- **Multilingual check-in messages:** English and Persian templates
  (`language="en"` / `"fa"`, locale tags like `"en-US"` accepted), each
  with a safety line telling the patient to contact the clinic or
  emergency services directly instead of waiting for a reply.
- **Keyword alerts:** a patient's reply is checked against
  clinic-configured alert keywords (with Persian normalisation for
  Arabic ي/ك and ZWNJ) so worrying replies reach a human sooner.
  Output: `urgent_review` / `review` / `routine`.

## Run

```bash
PYTHONPATH=src python3 examples/demo.py
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Example

```python
from datetime import date
from clinic_followup import (
    build_followup_schedule, classify_reply, prioritize_tasks,
    render_checkin_message,
)

tasks = build_followup_schedule("DEMO-001", date(2026, 12, 20), offsets=(1, 3, 7))
print(prioritize_tasks(tasks, date(2026, 12, 23))[0].status(date(2026, 12, 23)))
# overdue

print(render_checkin_message("Sara (demo)", "Sample Clinic", 3, language="en"))
# Hello Sara (demo), this is Sample Clinic. Today is 3 days after your
# visit — how are you feeling? If anything worries you, do not wait for
# a reply to this message; contact the clinic or emergency services directly.

print(render_checkin_message("سارا (دمو)", "کلینیک نمونه", 3))  # Persian (default)
print(classify_reply("از دیشب خونريزي شديد دارم"))  # urgent_review
```

## Honest limitations

- No database, SMS sending, UI, or login — pure logic only.
- Messages ship in English and Persian only; adding a language means
  adding one template, and a real clinic must approve its own wording.
- Keyword matching is simple: it does not understand negation
  ("I do NOT have severe pain") or sarcasm, and never replaces human
  judgement.
- Dates are Gregorian (Jalali dates live in
  [persian-business-ai-toolkit](https://github.com/pooya-haghighi/persian-business-ai-toolkit)).
- Real use requires the clinic to approve its own protocol, keyword list,
  and message wording, and to handle patient-data privacy separately.

License: MIT
