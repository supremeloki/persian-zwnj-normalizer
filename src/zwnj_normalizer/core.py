from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache

ZWNJ = "‌"
HALF_SPACE = ZWNJ


class NormalizationError(Exception):
    pass


@dataclass(frozen=True)
class PrefixRule:
    prefix: str
    requires_zwnj: bool = True

    def matches(self, word: str) -> bool:
        return word.startswith(self.prefix) and len(word) > len(self.prefix) + 1


@dataclass(frozen=True)
class SuffixRule:
    suffix: str
    requires_zwnj: bool = True

    def matches(self, word: str) -> bool:
        return word.endswith(self.suffix) and len(word) > len(self.suffix) + 1


PREFIXES: tuple[PrefixRule, ...] = (
    PrefixRule("می"),
    PrefixRule("نمی"),
    PrefixRule("بی", requires_zwnj=False),
)

SUFFIXES: tuple[SuffixRule, ...] = (
    SuffixRule("ها"),
    SuffixRule("های"),
    SuffixRule("هایی"),
    SuffixRule("تر"),
    SuffixRule("ترین"),
    SuffixRule("اش", requires_zwnj=False),
    SuffixRule("مان", requires_zwnj=False),
    SuffixRule("تان", requires_zwnj=False),
    SuffixRule("شان", requires_zwnj=False),
)

ARABIC_TO_PERSIAN = {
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

WORD_PATTERN: re.Pattern[str] = re.compile(r"[؀-ۿ‌]+")
MULTI_SPACE: re.Pattern[str] = re.compile(r"[ \t​]{2,}")
SPACE_BEFORE_PUNCT: re.Pattern[str] = re.compile(r" ([،؛؟!:.])")
PUNCT_NO_FOLLOWING_SPACE: re.Pattern[str] = re.compile(r"([،؛؟!:])(?=[^\s\d])")


@lru_cache(maxsize=4096)
def _fix_word_cached(word: str, apply_prefixes: bool, apply_suffixes: bool) -> str:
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
    def replacer(match: re.Match[str]) -> str:
        token = match.group(0)
        parts = token.split(ZWNJ)
        return ZWNJ.join(
            _fix_word_cached(part, apply_prefixes, apply_suffixes) for part in parts
        )

    return WORD_PATTERN.sub(replacer, text)


def normalize_characters(text: str) -> str:
    for source, target in ARABIC_TO_PERSIAN.items():
        text = text.replace(source, target)
    table = str.maketrans(
        {**{a: p for a, p in zip(ARABIC_DIGITS, PERSIAN_DIGITS)},
         **{d: p for d, p in zip(ASCII_DIGITS, PERSIAN_DIGITS)}}
    )
    return text.translate(table)


def normalize_spacing(text: str) -> str:
    text = text.replace(",", "،").replace(";", "؛").replace("?", "؟")
    text = MULTI_SPACE.sub(" ", text)
    text = SPACE_BEFORE_PUNCT.sub(r"\1", text)
    text = PUNCT_NO_FOLLOWING_SPACE.sub(r"\1 ", text)
    return text.strip()


def remove_diacritics(text: str) -> str:
    return re.sub(r"[ً-ْٰـ]", "", text)


def normalize_all(text: str, convert_digits: bool = True) -> str:
    result = remove_diacritics(text)
    result = normalize_characters(result) if convert_digits else normalize_characters(result)
    result = fix_half_spaces(result)
    result = normalize_spacing(result)
    return result
