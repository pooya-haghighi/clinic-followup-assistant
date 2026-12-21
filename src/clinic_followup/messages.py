"""Persian check-in message template for the simulated demo."""

from __future__ import annotations

_FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def render_checkin_message(patient_name: str, clinic_name: str, day_offset: int) -> str:
    """Render a friendly follow-up check-in message.

    The safety line tells the patient to contact the clinic or emergency
    services directly for anything worrying, instead of waiting for a
    reply to this message.
    """
    patient_name = patient_name.strip()
    clinic_name = clinic_name.strip()
    if not patient_name:
        raise ValueError("patient_name must not be empty")
    if not clinic_name:
        raise ValueError("clinic_name must not be empty")
    if not isinstance(day_offset, int) or isinstance(day_offset, bool) or day_offset <= 0:
        raise ValueError("day_offset must be a positive whole number")
    day = str(day_offset).translate(_FA_DIGITS)
    return (
        f"سلام {patient_name} عزیز، از {clinic_name} پیام می‌دهیم. "
        f"امروز روز {day} بعد از مراجعهٔ شماست؛ حالتان چطور است؟ "
        "اگر وضعیت نگران‌کننده‌ای دارید، منتظر پاسخ این پیام نمانید و "
        "مستقیم با کلینیک یا اورژانس تماس بگیرید."
    )
