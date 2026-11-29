"""Half-space placement and punctuation spacing."""

from __future__ import annotations

import re
from functools import lru_cache

from .chars import (
    DIACRITICS,
    MULTI_SPACE,
    PUNCTUATION,
    PUNCT_NO_FOLLOWING_SPACE,
    SPACE_BEFORE_PUNCT,
    WORD_CHARS,
    ZWNJ,
)
from .rules import PREFIXES, SUFFIXES


@lru_cache(maxsize=4096)
def _fix_word(word: str, apply_prefixes: bool, apply_suffixes: bool) -> str:
    """Return one half-space-free word with the half-spaces put back in place."""
    result = word.replace(ZWNJ, "")
    if apply_prefixes:
        for rule in PREFIXES:
            if rule.matches(result):
                if rule.requires_zwnj:
                    return result[: len(rule.prefix)] + ZWNJ + result[len(rule.prefix):]
                break
    if apply_suffixes:
        for rule in SUFFIXES:
            if rule.matches(result):
                cut = len(result) - len(rule.suffix)
                if rule.requires_zwnj:
                    return result[:cut] + ZWNJ + result[cut:]
                break
    return result


def fix_half_spaces(text: str, apply_prefixes: bool = True, apply_suffixes: bool = True) -> str:
    """Insert the half-space after ``می``/``نمی`` and before ``ها``/``تر``/...

    Words that already contain a half-space are rebuilt part by part, so the
    call is idempotent: running it twice gives the same string.
    """

    def replacer(match: re.Match[str]) -> str:
        token = match.group(0)
        parts = token.split(ZWNJ)
        return ZWNJ.join(_fix_word(part, apply_prefixes, apply_suffixes) for part in parts)

    return WORD_CHARS.sub(replacer, text)


def normalize_spacing(text: str) -> str:
    """Collapse runs of spaces, fix punctuation marks and their spacing."""
    for source, target in PUNCTUATION.items():
        text = text.replace(source, target)
    text = MULTI_SPACE.sub(" ", text)
    text = SPACE_BEFORE_PUNCT.sub(r"\1", text)
    text = PUNCT_NO_FOLLOWING_SPACE.sub(r"\1 ", text)
    return text.strip()


def remove_diacritics(text: str) -> str:
    """Drop harakat and tatweel, which Persian text rarely needs."""
    return DIACRITICS.sub("", text)


__all__ = ["fix_half_spaces", "normalize_spacing", "remove_diacritics"]
