"""Multilingual check-in message templates for the simulated demo.

English and Persian templates share the same structure and the same
safety line: for anything worrying, contact the clinic or emergency
services directly instead of waiting for a reply.
"""

from __future__ import annotations

_FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

SUPPORTED_LANGUAGES = ("en", "fa")


def _normalise_language(language: str) -> str:
    """Resolve a locale-style tag (``en-US``, ``FA-ir``) to its base code."""
    if not isinstance(language, str):
        raise ValueError(
            f"language must be one of {SUPPORTED_LANGUAGES}, got {language!r}"
        )
    base = language.strip().lower().replace("_", "-").split("-", 1)[0]
    if base not in SUPPORTED_LANGUAGES:
        raise ValueError(
            f"language must be one of {SUPPORTED_LANGUAGES}, got {language!r}"
        )
    return base


def render_checkin_message(
    patient_name: str,
    clinic_name: str,
    day_offset: int,
    language: str = "fa",
) -> str:
    """Render a friendly follow-up check-in message.

    ``language`` is ``"fa"`` (Persian, the default) or ``"en"``
    (English); locale tags such as ``"en-US"`` or ``"fa-IR"`` are
    accepted. The safety line tells the patient to contact the clinic
    or emergency services directly for anything worrying, instead of
    waiting for a reply to this message.
    """
    patient_name = patient_name.strip()
    clinic_name = clinic_name.strip()
    if not patient_name:
        raise ValueError("patient_name must not be empty")
    if not clinic_name:
        raise ValueError("clinic_name must not be empty")
    if not isinstance(day_offset, int) or isinstance(day_offset, bool) or day_offset <= 0:
        raise ValueError("day_offset must be a positive whole number")
    if _normalise_language(language) == "en":
        unit = "day" if day_offset == 1 else "days"
        return (
            f"Hello {patient_name}, this is {clinic_name}. "
            f"Today is {day_offset} {unit} after your visit — how are you feeling? "
            "If anything worries you, do not wait for a reply to this message; "
            "contact the clinic or emergency services directly."
        )
    day = str(day_offset).translate(_FA_DIGITS)
    return (
        f"سلام {patient_name} عزیز، از {clinic_name} پیام می‌دهیم. "
        f"امروز روز {day} بعد از مراجعهٔ شماست؛ حالتان چطور است؟ "
        "اگر وضعیت نگران‌کننده‌ای دارید، منتظر پاسخ این پیام نمانید و "
        "مستقیم با کلینیک یا اورژانس تماس بگیرید."
    )
