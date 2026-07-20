"""Tests for the complexity detector."""

from __future__ import annotations

from analyzer.config import AnalyzerConfig
from analyzer.detectors.complexity_detector import ComplexityDetector
from helpers import run_detector

CONFIG = AnalyzerConfig(max_cyclomatic_complexity=3, max_loop_nesting=2)


def rules_for(source: str):
    return {i.rule for i in run_detector(ComplexityDetector(CONFIG), source)}


def test_high_complexity_detected():
    source = (
        "def f(x):\n"
        "    if x > 0:\n"
        "        return 1\n"
        "    elif x < 0:\n"
        "        return 2\n"
        "    for i in range(x):\n"
        "        if i:\n"
        "            return i\n"
        "    return 0\n"
    )
    assert "high-complexity" in rules_for(source)


def test_deep_nesting_detected():
    source = (
        "def f():\n"
        "    for i in range(3):\n"
        "        for j in range(3):\n"
        "            for k in range(3):\n"
        "                pass\n"
    )
    assert "deep-nesting" in rules_for(source)


def test_simple_function_ok():
    source = "def f():\n    return 1\n"
    assert rules_for(source) == set()
