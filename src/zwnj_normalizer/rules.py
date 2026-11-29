"""Prefix and suffix rules that decide where a half-space belongs."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PrefixRule:
    """A prefix such as ``می`` that is glued to the stem with a half-space."""

    prefix: str
    requires_zwnj: bool = True

    def matches(self, word: str) -> bool:
        # A rule only applies when at least two letters are left for the stem.
        return word.startswith(self.prefix) and len(word) > len(self.prefix) + 1


@dataclass(frozen=True)
class SuffixRule:
    """A suffix such as ``ها`` that is glued to the stem with a half-space."""

    suffix: str
    requires_zwnj: bool = True

    def matches(self, word: str) -> bool:
        return word.endswith(self.suffix) and len(word) > len(self.suffix) + 1


# Order matters: the longest matching prefix/suffix is listed first.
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

__all__ = ["PREFIXES", "SUFFIXES", "PrefixRule", "SuffixRule"]
