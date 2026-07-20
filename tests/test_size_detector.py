"""Tests for the size/structure detector."""

from __future__ import annotations

from analyzer.config import AnalyzerConfig
from analyzer.detectors.size_detector import SizeDetector
from helpers import run_detector

CONFIG = AnalyzerConfig(
    max_function_lines=3, max_class_lines=3, max_parameters=2, max_local_variables=2
)


def rules_for(source: str):
    issues = run_detector(SizeDetector(CONFIG), source)
    return {issue.rule for issue in issues}


def test_long_function_detected():
    source = "def f():\n" + "\n".join("    x = 1" for _ in range(5)) + "\n"
    assert "long-function" in rules_for(source)


def test_normal_function_ok():
    source = "def f():\n    return 1\n"
    assert "long-function" not in rules_for(source)


def test_too_many_parameters():
    source = "def f(a, b, c):\n    return a\n"
    assert "too-many-parameters" in rules_for(source)


def test_too_many_locals():
    source = "def f():\n    a=1\n    b=2\n    c=3\n    return a\n"
    assert "too-many-locals" in rules_for(source)


def test_long_class_detected():
    source = "class C:\n" + "\n".join("    x = 1" for _ in range(5)) + "\n"
    assert "long-class" in rules_for(source)


def test_large_file_detected():
    source = "\n".join("x = 1" for _ in range(10)) + "\n"
    config = AnalyzerConfig(max_file_lines=3)
    issues = run_detector(SizeDetector(config), source)
    assert any(i.rule == "large-file" for i in issues)
