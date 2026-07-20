"""Markdown report."""
from __future__ import annotations

from typing import List

from ..models import AnalysisResult, Severity
from .base import ReportGenerator


class MarkdownReport(ReportGenerator):
    """GitHub-flavoured Markdown report suitable for PR comments."""

    extension = ".md"

    def render(self, result: AnalysisResult) -> str:
        lines: List[str] = []
        lines.append("# Code Quality Report")
        lines.append("")
        lines.append(f"**Target:** `{result.root}`  ")
        lines.append(f"**Files analyzed:** {result.analyzed_files}  ")
        lines.append(f"**Scan time:** {result.scan_time_seconds:.3f}s")
        lines.append("")

        counts = result.severity_counts
        lines.append(
            f"**Summary:** {counts[Severity.INFO]} info, "
            f"{counts[Severity.WARNING]} warning, {counts[Severity.ERROR]} error"
        )
        lines.append("")

        if not result.issues:
            lines.append("_No issues found._")
            return "\n".join(lines)

        lines.append("| Severity | Rule | Path | Line | Message |")
        lines.append("| --- | --- | --- | --- | --- |")
        for issue in result.issues:
            lines.append(
                "| {sev} | {rule} | `{path}` | {line} | {msg} |".format(
                    sev=issue.severity.value,
                    rule=issue.rule,
                    path=issue.path,
                    line=issue.line,
                    msg=issue.message,
                )
            )
        return "\n".join(lines)
