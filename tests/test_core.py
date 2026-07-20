"""Tests for the analysis orchestrator."""

from __future__ import annotations

from pathlib import Path

from analyzer.config import AnalyzerConfig
from analyzer.core import ProjectAnalyzer, build_default_detectors


def _write_project(tmp_path: Path) -> Path:
    (tmp_path / "good.py").write_text(
        "'''module'''\n\ndef f():\n    '''ok'''\n    return 1\n"
    )
    (tmp_path / "bad.py").write_text("import os\ntry:\n    pass\nexcept:\n    pass\n")
    return tmp_path


def test_build_default_detectors_counts():
    per_file, cross_file = build_default_detectors(AnalyzerConfig())
    assert len(per_file) == 4
    assert len(cross_file) == 1


def test_analyze_finds_issues(tmp_path: Path):
    root = _write_project(tmp_path)
    per_file, cross_file = build_default_detectors(AnalyzerConfig())
    analyzer = ProjectAnalyzer(AnalyzerConfig(), per_file, cross_file)
    result = analyzer.analyze(root)
    assert result.analyzed_files == 2
    rules = {issue.rule for issue in result.issues}
    assert "bare-except" in rules
    assert "unused-import" in rules


def test_analyze_skips_syntax_error_file(tmp_path: Path):
    (tmp_path / "broken.py").write_text("def f(:\n    pass\n")
    (tmp_path / "ok.py").write_text("x = 1\n")
    per_file, cross_file = build_default_detectors(AnalyzerConfig())
    analyzer = ProjectAnalyzer(AnalyzerConfig(), per_file, cross_file)
    result = analyzer.analyze(tmp_path)
    # Broken file is skipped; ok.py is analyzed.
    assert result.analyzed_files == 1


def test_analyze_respects_exclude(tmp_path: Path):
    root = _write_project(tmp_path)
    (root / "skip.py").write_text("import os\n")
    per_file, cross_file = build_default_detectors(AnalyzerConfig())
    analyzer = ProjectAnalyzer(AnalyzerConfig(), per_file, cross_file)
    result = analyzer.analyze(root, excludes=["skip.py"])
    paths = {str(issue.path) for issue in result.issues}
    assert not any("skip.py" in p for p in paths)
