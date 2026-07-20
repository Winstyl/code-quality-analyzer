"""Tests for the report generators."""

from __future__ import annotations

from pathlib import Path

from analyzer.models import AnalysisResult, FileResult, Issue, Severity
from analyzer.reports import (
    ConsoleReport,
    HtmlReport,
    JsonReport,
    MarkdownReport,
)


def _result() -> AnalysisResult:
    result = AnalysisResult(root=Path("demo"), analyzed_files=1, scan_time_seconds=0.01)
    result.files.append(
        FileResult(
            Path("demo/bad.py"),
            5,
            [Issue("bare-except", "boom", Path("demo/bad.py"), 2, Severity.ERROR)],
        )
    )
    return result


def _bad_result() -> AnalysisResult:
    result = AnalysisResult(root=Path("."), analyzed_files=1)
    result.files.append(
        FileResult(
            Path("a.py"),
            1,
            [
                Issue(
                    "x", "<script>alert(1)</script>", Path("a.py"), 1, Severity.WARNING
                )
            ],
        )
    )
    return result


def test_console_report_renders():
    text = ConsoleReport().render(_result())
    assert "Code Quality Analyzer" in text
    assert "bare-except" in text


def test_json_report_round_trips():
    import json

    data = json.loads(JsonReport().render(_result()))
    assert data["analyzed_files"] == 1
    assert data["files"][0]["issues"][0]["rule"] == "bare-except"


def test_html_report_escapes():
    out = HtmlReport().render(_result())
    assert "<td>bare-except</td>" in out
    # A payload containing markup must be escaped, not injected.
    bad = _bad_result()
    assert "<script>" not in HtmlReport().render(bad)


def test_markdown_report_table():
    text = MarkdownReport().render(_result())
    assert "| Severity | Rule |" in text
    assert "bare-except" in text


def test_report_write_creates_file(tmp_path: Path):
    path = JsonReport().write(_result(), tmp_path, "report")
    assert path.exists()
    assert path.suffix == ".json"
