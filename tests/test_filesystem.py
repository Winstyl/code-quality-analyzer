"""Tests for filesystem discovery and config helpers."""

from __future__ import annotations

from pathlib import Path

from analyzer.config import AnalyzerConfig
from analyzer.utils.filesystem import (
    discover_python_files,
    iter_excludes,
    read_source,
)


def test_discover_skips_excluded(tmp_path: Path):
    (tmp_path / "keep.py").write_text("x = 1\n")
    excluded = tmp_path / ".venv"
    excluded.mkdir()
    (excluded / "skip.py").write_text("y = 2\n")
    found = discover_python_files(tmp_path, excludes=AnalyzerConfig().default_excludes)
    paths = {p.name for p in found}
    assert "keep.py" in paths
    assert "skip.py" not in paths


def test_discover_extra_exclude(tmp_path: Path):
    (tmp_path / "a.py").write_text("x = 1\n")
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "b.py").write_text("y = 2\n")
    found = discover_python_files(tmp_path, excludes=["tests"])
    assert all("tests" not in p.parts for p in found)


def test_read_source(tmp_path: Path):
    path = tmp_path / "f.py"
    path.write_text("x = 1\n", encoding="utf-8")
    assert read_source(path) == "x = 1\n"


def test_iter_excludes_merges():
    merged = iter_excludes(["a", "b"], ["c"])
    assert merged == ["a", "b", "c"]
