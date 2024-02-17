from .core import (
    HALF_SPACE,
    NormalizationError,
    PrefixRule,
    SuffixRule,
    ZWNJ,
    fix_half_spaces,
    normalize_all,
    normalize_characters,
    normalize_spacing,
    remove_diacritics,
)

__all__ = [
    "HALF_SPACE",
    "NormalizationError",
    "PrefixRule",
    "SuffixRule",
    "ZWNJ",
    "fix_half_spaces",
    "normalize_all",
    "normalize_characters",
    "normalize_spacing",
    "remove_diacritics",
]

__version__ = "0.1.0"
