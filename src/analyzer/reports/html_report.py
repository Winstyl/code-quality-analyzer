"""HTML report (values are escaped to avoid self-XSS from source text)."""
from __future__ import annotations

import html
from typing import List

from ..models import AnalysisResult, Severity
from .base import ReportGenerator

_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <title>Code Quality Report</title>
  <style>
    body {{ font-family: -apple-system, Arial, sans-serif; margin: 2rem; }}
    h1 {{ margin-bottom: .25rem; }}
    table {{ border-collapse: collapse; width: 100%; margin-top: 1rem; }}
    th, td {{ border: 1px solid #ccc; padding: .5rem; text-align: left; vertical-align: top; }}
    th {{ background: #f4f4f4; }}
    .error {{ color: #b00020; font-weight: bold; }}
    .warning {{ color: #b8860b; }}
  </style>
</head>
<body>
  <h1>Code Quality Report</h1>
  <p><strong>Target:</strong> {root}</p>
  <p><strong>Files analyzed:</strong> {files}</p>
  <p><strong>Info:</strong> {info} &nbsp; <strong>Warnings:</strong> {warning}
     &nbsp; <strong>Errors:</strong> {error}</p>
  <table>
    <tr><th>Severity</th><th>Rule</th><th>Path</th><th>Line</th><th>Message</th></tr>
    {rows}
  </table>
</body>
</html>
"""


class HtmlReport(ReportGenerator):
    """Static HTML table of all findings."""

    extension = ".html"

    def render(self, result: AnalysisResult) -> str:
        rows: List[str] = []
        for issue in result.issues:
            cls = issue.severity.value
            rows.append(
                "<tr class='{cls}'>".format(cls=cls)
                + _cell(issue.severity.value)
                + _cell(issue.rule)
                + _cell(str(issue.path))
                + _cell(str(issue.line))
                + _cell(issue.message)
                + "</tr>"
            )
        counts = result.severity_counts
        return _TEMPLATE.format(
            root=html.escape(str(result.root)),
            files=result.analyzed_files,
            info=counts[Severity.INFO],
            warning=counts[Severity.WARNING],
            error=counts[Severity.ERROR],
            rows="".join(rows),
        )


def _cell(value: str) -> str:
    return "<td>{0}</td>".format(html.escape(value))
