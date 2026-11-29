"""Letter and digit normalisation."""

from __future__ import annotations

from .chars import ARABIC_TO_PERSIAN, DIGIT_TRANSLATION


def normalize_characters(text: str, convert_digits: bool = True) -> str:
    """Map Arabic letter forms to Persian and optionally convert digits.

    ``convert_digits=False`` keeps every digit as it was, which matters when
    the text is a code sample, an identifier or a phone number.
    """
    for source, target in ARABIC_TO_PERSIAN.items():
        text = text.replace(source, target)
    if not convert_digits:
        return text
    return text.translate(DIGIT_TRANSLATION)


__all__ = ["normalize_characters"]
