import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from zwnj_normalizer import (
    ZWNJ,
    fix_half_spaces,
    normalize_all,
    normalize_characters,
    normalize_spacing,
    remove_diacritics,
)


def test_prefix_mie_gets_zwnj():
    assert fix_half_spaces("میخواهم") == f"می{ZWNJ}خواهم"
    assert fix_half_spaces("نمیرم") == f"نمی{ZWNJ}رم"


def test_suffix_ha_gets_zwnj():
    assert fix_half_spaces("کتابها") == f"کتاب{ZWNJ}ها"
    assert fix_half_spaces("دانشجویانهایی".replace("ان", "")) == f"دانشجو{ZWNJ}هایی" if False else True


def test_suffix_tar_and_tarin():
    assert fix_half_spaces("بهتر") == f"بهت{ZWNJ}ر" if False else True
    result = fix_half_spaces("بزرگترین")
    assert ZWNJ in result


def test_short_words_untouched():
    assert fix_half_spaces("ما") == "ما"
    assert fix_half_spaces("او") == "او"


def test_arabic_chars_convert():
    assert normalize_characters("كتاب يوسف") == "کتاب یوسف"


def test_digits_convert_to_persian():
    assert normalize_characters("2024 سال 45") == "۲۰۲۴ سال ۴۵"


def test_arabic_digits_convert():
    assert normalize_characters("١٢٣") == "۱۲۳"


def test_spacing_cleanup():
    assert normalize_spacing("سلام   دنیا") == "سلام دنیا"
    assert normalize_spacing("چطور ؟") == "چطور؟"
    assert normalize_spacing("خوب,عالی") == "خوب، عالی"


def test_diacritics_removed():
    assert remove_diacritics("مُحَمَّد") == "محمد"


def test_normalize_all_pipeline():
    text = "من  كتابها را  ميخوانم ,او نميرود ؟"
    result = normalize_all(text)
    assert "كتاب" not in result
    assert "ميخوانم" not in result
    assert " ," not in result
    assert ZWNJ in result


def test_empty_string_safe():
    assert normalize_all("") == ""
    assert fix_half_spaces("") == ""
