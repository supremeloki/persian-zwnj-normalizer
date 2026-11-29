import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from zwnj_normalizer import normalize_characters


def test_arabic_letters_always_convert():
    assert normalize_characters("كتاب") == "کتاب"
    assert normalize_characters("ي") == "ی"


def test_digits_convert_by_default():
    assert normalize_characters("0123456789") == "۰۱۲۳۴۵۶۷۸۹"


def test_digits_can_be_kept():
    assert normalize_characters("2024", convert_digits=False) == "2024"


def test_digits_off_still_fixes_letters():
    assert normalize_characters("كتاب 5", convert_digits=False) == "کتاب 5"


def test_mixed_digit_scripts():
    assert normalize_characters("1٢۳") == "۱۲۳"


def test_conversion_is_stable():
    once = normalize_characters("كتابها 1402")
    assert normalize_characters(once) == once


def test_text_without_targets_is_unchanged():
    assert normalize_characters("") == ""
    assert normalize_characters("123 abc") == "۱۲۳ abc"
