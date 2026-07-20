"""Console summary report."""
from __future__ import annotations

from collections import Counter
from typing import List

from ..models import AnalysisResult, Severity
from .base import ReportGenerator


class ConsoleReport(ReportGenerator):
    """Human-readable summary printed to the terminal."""

    extension = ""

    def render(self, result: AnalysisResult) -> str:
        lines: List[str] = []
        lines.append("=" * 60)
        lines.append("Code Quality Analyzer — Summary")
        lines.append("=" * 60)
        lines.append(f"Target: {result.root}")
        lines.append(f"Files analyzed: {result.analyzed_files}")
        lines.append(f"Scan time: {result.scan_time_seconds:.3f}s")
        counts = result.severity_counts
        lines.append(
            "Issues: {} info, {} warning, {} error".format(
                counts[Severity.INFO], counts[Severity.WARNING], counts[Severity.ERROR]
            )
        )

        by_rule = Counter(issue.rule for issue in result.issues)
        if by_rule:
            lines.append("")
            lines.append("By rule:")
            for rule, count in sorted(by_rule.items()):
                lines.append(f"  {rule:<22} {count}")

        worst = sorted(
            result.issues, key=lambda i: (i.severity, i.path, i.line), reverse=True
        )
        if worst:
            lines.append("")
            lines.append("Sample findings:")
            for issue in worst[:10]:
                lines.append(
                    f"  [{issue.severity.value}] {issue.path}:{issue.line} "
                    f"{issue.rule} — {issue.message}"
                )
        lines.append("=" * 60)
        return "\n".join(lines)
