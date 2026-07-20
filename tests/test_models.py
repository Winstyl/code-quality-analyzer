"""Tests for the shared data models."""

from __future__ import annotations

from pathlib import Path

from analyzer.models import AnalysisResult, FileResult, Issue, Severity


def test_severity_ordering():
    assert Severity.INFO < Severity.WARNING < Severity.ERROR


def test_issue_to_dict():
    issue = Issue("rule", "msg", Path("a.py"), 3, Severity.WARNING, "cat")
    data = issue.to_dict()
    assert data["rule"] == "rule"
    assert data["severity"] == "warning"
    assert data["path"] == "a.py"


def test_file_result_severity_counts():
    fr = FileResult(
        Path("a.py"),
        10,
        [
            Issue("r", "m", Path("a.py"), 1, Severity.INFO),
            Issue("r", "m", Path("a.py"), 2, Severity.ERROR),
        ],
    )
    counts = fr.severity_counts
    assert counts[Severity.INFO] == 1
    assert counts[Severity.ERROR] == 1
    assert counts[Severity.WARNING] == 0


def test_analysis_result_flatten_and_counts():
    result = AnalysisResult(
        root=Path("."),
        files=[
            FileResult(
                Path("a.py"), 1, [Issue("r", "m", Path("a.py"), 1, Severity.WARNING)]
            ),
            FileResult(Path("b.py"), 1, []),
        ],
        analyzed_files=2,
    )
    assert len(result.issues) == 1
    assert result.severity_counts[Severity.WARNING] == 1
