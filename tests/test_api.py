import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from zwnj_normalizer import NormalizationError, ZWNJ, normalize_all


def test_default_run_converts_everything():
    assert normalize_all("ساعت 12") == "ساعت ۱۲"
    assert normalize_all("كتابها") == f"کتاب{ZWNJ}ها"


def test_digits_can_be_kept():
    assert normalize_all("ساعت 12", convert_digits=False) == "ساعت 12"


def test_pipeline_is_idempotent():
    once = normalize_all("مُحَمَّد كتابها را ميخواند ؟")
    assert normalize_all(once) == once


def test_pipeline_handles_paragraphs():
    text = "سلام  دنيا ,من  كتابها را  ميخوانم !"
    result = normalize_all(text)
    assert " ," not in result
    assert " !" not in result
    assert "  " not in result
    assert ZWNJ in result


def test_empty_and_whitespace_only():
    assert normalize_all("") == ""
    assert normalize_all("   ") == ""


def test_error_type_is_exported():
    assert issubclass(NormalizationError, Exception)
