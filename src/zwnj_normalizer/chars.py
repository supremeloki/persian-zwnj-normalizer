"""Character tables: the half-space, Arabic-to-Persian letters, digits and patterns.

Every table lives here so the rest of the package never inlines a literal.
"""

from __future__ import annotations

import re

ZWNJ = "\u200c"
HALF_SPACE = ZWNJ

ARABIC_TO_PERSIAN: dict[str, str] = {
    "ي": "ی",
    "ك": "ک",
    "ة": "ه",
    "ؤ": "و",
    "إ": "ا",
    "أ": "ا",
}

PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"
ASCII_DIGITS = "0123456789"

# Arabic-Indic and ASCII digits both end up as Persian digits.
DIGIT_TRANSLATION = str.maketrans(
    {
        **{a: p for a, p in zip(ARABIC_DIGITS, PERSIAN_DIGITS)},
        **{d: p for d, p in zip(ASCII_DIGITS, PERSIAN_DIGITS)},
    }
)

PUNCTUATION: dict[str, str] = {",": "،", ";": "؛", "?": "؟"}

# Harakat, tanwin, shadda, superscript alef and tatweel.
DIACRITICS = re.compile("[ً-ْٰـ]")

WORD_CHARS = re.compile("[؀-ۿ\u200c]+")
MULTI_SPACE = re.compile("[ \t\u200b]{2,}")
SPACE_BEFORE_PUNCT = re.compile(r" ([،؛؟!:.])")
PUNCT_NO_FOLLOWING_SPACE = re.compile(r"([،؛؟!:])(?=[^\s\d])")

__all__ = [
    "ARABIC_DIGITS",
    "ARABIC_TO_PERSIAN",
    "ASCII_DIGITS",
    "DIACRITICS",
    "DIGIT_TRANSLATION",
    "HALF_SPACE",
    "MULTI_SPACE",
    "PERSIAN_DIGITS",
    "PUNCTUATION",
    "PUNCT_NO_FOLLOWING_SPACE",
    "SPACE_BEFORE_PUNCT",
    "WORD_CHARS",
    "ZWNJ",
]
