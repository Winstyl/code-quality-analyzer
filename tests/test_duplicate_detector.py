"""Tests for the cross-file duplicate detector."""

from __future__ import annotations

from pathlib import Path

from analyzer.config import AnalyzerConfig
from analyzer.detectors.base import FileInput
from analyzer.detectors.duplicate_detector import DuplicateDetector

BLOCK = "\n".join(f"    x = {i}" for i in range(1, 7))


def _single_file_with_repeat() -> str:
    return (
        "def f():\n"
        f"{BLOCK}\n"
        "    return x\n"
        "\n"
        "def g():\n"
        f"{BLOCK}\n"
        "    return x\n"
    )


def test_duplicate_block_detected_in_file():
    source = _single_file_with_repeat()
    files = [FileInput(Path("one.py"), source)]
    issues = DuplicateDetector(AnalyzerConfig()).detect(files)
    assert len(issues) >= 2
    assert all(i.rule == "duplicate-code" for i in issues)


def test_no_duplicate_in_unique_file():
    source = "def a():\n" + "\n".join("    x = 1" for _ in range(6)) + "\n"
    files = [FileInput(Path("one.py"), source)]
    assert DuplicateDetector(AnalyzerConfig()).detect(files) == []


def test_blank_windows_ignored():
    block = "\n".join("" for _ in range(6))
    files = [
        FileInput(Path("one.py"), f"def a():\n{block}\n"),
        FileInput(Path("two.py"), f"def b():\n{block}\n"),
    ]
    assert DuplicateDetector(AnalyzerConfig()).detect(files) == []
