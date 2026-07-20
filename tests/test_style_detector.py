"""Tests for the style detector."""

from __future__ import annotations

from analyzer.detectors.style_detector import StyleDetector
from helpers import run_detector


def rules_for(source: str):
    return {i.rule for i in run_detector(StyleDetector(), source)}


def test_unused_import_flagged():
    assert "unused-import" in rules_for("import os\nx = 1\n")


def test_used_import_not_flagged():
    assert "unused-import" not in rules_for("import os\nos.getcwd()\n")


def test_from_import_unused_flagged():
    assert "unused-import" in rules_for("from math import sqrt\nx = 1\n")


def test_future_import_ignored():
    assert "unused-import" not in rules_for(
        "from __future__ import annotations\nx = 1\n"
    )


def test_bare_except_flagged():
    source = "try:\n    pass\nexcept:\n    pass\n"
    rules = rules_for(source)
    assert "bare-except" in rules
    assert "empty-except" in rules


def test_typed_empty_except_only_empty():
    source = "try:\n    pass\nexcept ValueError:\n    pass\n"
    rules = rules_for(source)
    assert "bare-except" not in rules
    assert "empty-except" in rules


def test_non_empty_except_ok():
    source = "try:\n    pass\nexcept ValueError:\n    print('e')\n"
    assert "empty-except" not in rules_for(source)


def test_missing_docstrings():
    source = "def f():\n    return 1\nclass C:\n    pass\n"
    rules = rules_for(source)
    assert "missing-docstring" in rules


def test_docstring_rolled_up_ok():
    source = "'''module'''\n\ndef f():\n    '''fn'''\n    return 1\n"
    assert "missing-docstring" not in rules_for(source)


def test_docstring_present_ok():
    source = "'''module'''\n\ndef f():\n    '''fn'''\n    return 1\n"
    assert "missing-docstring" not in rules_for(source)
