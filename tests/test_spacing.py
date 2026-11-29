import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from zwnj_normalizer import ZWNJ, fix_half_spaces, normalize_spacing, remove_diacritics


def test_latin_words_are_left_alone():
    assert fix_half_spaces("hello-kitty") == "hello-kitty"
    assert fix_half_spaces("v1.2.3") == "v1.2.3"


def test_existing_half_space_is_kept():
    word = f"می{ZWNJ}روم"
    assert fix_half_spaces(word) == word


def test_half_space_is_idempotent():
    once = fix_half_spaces("میخواهم کتابها را بخوانم")
    assert fix_half_spaces(once) == once
    assert once.count(ZWNJ) >= 2


def test_rules_can_be_switched_off():
    assert fix_half_spaces("کتابها", apply_prefixes=False) == f"کتاب{ZWNJ}ها"
    assert fix_half_spaces("میخواهم", apply_suffixes=False) == f"می{ZWNJ}خواهم"
    assert fix_half_spaces("میخواهم", apply_prefixes=False, apply_suffixes=False) == "میخواهم"


def test_punctuation_gets_a_following_space():
    assert normalize_spacing("خوب،عالی") == "خوب، عالی"
    assert normalize_spacing("چرا؟چون") == "چرا؟ چون"


def test_punctuation_loses_a_leading_space():
    assert normalize_spacing("چطور ؟") == "چطور؟"
    assert normalize_spacing("سلام !") == "سلام!"


def test_digits_after_punctuation_are_not_split():
    assert normalize_spacing("عدد:۱۲") == "عدد:۱۲"


def test_multiple_spaces_collapse():
    assert normalize_spacing("سلام   دنیا") == "سلام دنیا"
    assert normalize_spacing("  سلام  ") == "سلام"


def test_diacritics_and_tatweel_are_dropped():
    assert remove_diacritics("کِتابْ") == "کتاب"
    assert remove_diacritics("مُحَمَّد") == "محمد"
    assert remove_diacritics("مـــن") == "من"
