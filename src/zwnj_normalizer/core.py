"""The public pipeline: one call that cleans a whole Persian paragraph."""

from __future__ import annotations

from .characters import normalize_characters
from .chars import (
    HALF_SPACE,
    PERSIAN_DIGITS,
    ZWNJ,
    ARABIC_TO_PERSIAN,
    DIGIT_TRANSLATION,
)
from .rules import PREFIXES, SUFFIXES, PrefixRule, SuffixRule
from .spacing import fix_half_spaces, normalize_spacing, remove_diacritics


class NormalizationError(Exception):
    """Raised when a normalisation step cannot be applied to the input."""


def normalize_all(text: str, convert_digits: bool = True) -> str:
    """Run the full pipeline: diacritics, characters, half-spaces, spacing.

    The order is deliberate. Diacritics go first because they sit between the
    letters that the half-space rules match on, and spacing goes last because
    it is the only step that may change the number of characters.
    """
    result = remove_diacritics(text)
    result = normalize_characters(result, convert_digits=convert_digits)
    result = fix_half_spaces(result)
    result = normalize_spacing(result)
    return result


__all__ = [
    "ARABIC_TO_PERSIAN",
    "DIGIT_TRANSLATION",
    "HALF_SPACE",
    "NormalizationError",
    "PERSIAN_DIGITS",
    "PREFIXES",
    "PrefixRule",
    "SUFFIXES",
    "SuffixRule",
    "ZWNJ",
    "fix_half_spaces",
    "normalize_all",
    "normalize_characters",
    "normalize_spacing",
    "remove_diacritics",
]
