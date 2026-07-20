"""Shared data models for analysis results."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import List


class Severity(str, Enum):
    """Severity levels, ordered from least to most serious."""

    INFO = "info"
    WARNING = "warning"
    ERROR = "error"

    def __lt__(self, other: "Severity") -> bool:
        order = {Severity.INFO: 0, Severity.WARNING: 1, Severity.ERROR: 2}
        return order[self] < order[other]


@dataclass
class Issue:
    """A single quality problem found in a source file."""

    rule: str
    message: str
    path: Path
    line: int
    severity: Severity
    category: str = ""

    def to_dict(self) -> dict:
        return {
            "rule": self.rule,
            "message": self.message,
            "path": str(self.path),
            "line": self.line,
            "severity": self.severity.value,
            "category": self.category,
        }


@dataclass
class FileResult:
    """Per-file summary aggregating issues and basic metrics."""

    path: Path
    line_count: int
    issues: List[Issue] = field(default_factory=list)

    @property
    def severity_counts(self) -> dict:
        counts = {Severity.INFO: 0, Severity.WARNING: 0, Severity.ERROR: 0}
        for issue in self.issues:
            counts[issue.severity] += 1
        return counts


@dataclass
class AnalysisResult:
    """The complete result of analysing a project."""

    root: Path
    files: List[FileResult] = field(default_factory=list)
    analyzed_files: int = 0
    scan_time_seconds: float = 0.0

    @property
    def issues(self) -> List[Issue]:
        merged: List[Issue] = []
        for file_result in self.files:
            merged.extend(file_result.issues)
        return merged

    @property
    def severity_counts(self) -> dict:
        counts = {Severity.INFO: 0, Severity.WARNING: 0, Severity.ERROR: 0}
        for issue in self.issues:
            counts[issue.severity] += 1
        return counts
