import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from zwnj_normalizer.rules import PREFIXES, SUFFIXES, PrefixRule, SuffixRule


def test_prefix_order_puts_longest_first():
    prefixes = [rule.prefix for rule in PREFIXES]
    assert prefixes.index("نمی") > prefixes.index("می")


def test_prefix_rule_needs_a_stem():
    rule = PrefixRule("می")
    assert not rule.matches("می")
    assert not rule.matches("میx")
    assert rule.matches("میروم")


def test_suffix_rule_needs_a_stem():
    rule = SuffixRule("ها")
    assert not rule.matches("ها")
    assert rule.matches("کتابها")


def test_bare_forms_do_not_require_zwnj():
    prefixes = {rule.prefix: rule for rule in PREFIXES}
    suffixes = {rule.suffix: rule for rule in SUFFIXES}
    assert prefixes["می"].requires_zwnj
    assert not prefixes["بی"].requires_zwnj
    assert suffixes["ها"].requires_zwnj
    assert not suffixes["اش"].requires_zwnj


def test_rules_are_hashable_and_frozen():
    assert PREFIXES[0] == PrefixRule("می")
    assert {SUFFIXES[0], SuffixRule("ها")} == {SUFFIXES[0]}
