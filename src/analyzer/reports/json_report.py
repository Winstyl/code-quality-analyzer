"""JSON report."""
from __future__ import annotations

import json

from ..models import AnalysisResult
from .base import ReportGenerator


class JsonReport(ReportGenerator):
    """Machine-readable report (one object per file + flat issue list)."""

    extension = ".json"

    def render(self, result: AnalysisResult) -> str:
        payload = {
            "root": str(result.root),
            "analyzed_files": result.analyzed_files,
            "scan_time_seconds": round(result.scan_time_seconds, 4),
            "severity_counts": {
                severity.value: count
                for severity, count in result.severity_counts.items()
            },
            "files": [
                {
                    "path": str(file_result.path),
                    "line_count": file_result.line_count,
                    "issues": [issue.to_dict() for issue in file_result.issues],
                }
                for file_result in result.files
            ],
        }
        return json.dumps(payload, indent=2)
