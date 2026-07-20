"""Code Quality Analyzer — a lightweight Python static analysis tool."""

from __future__ import annotations

__version__ = "1.0.0"

from .config import AnalyzerConfig
from .core import ProjectAnalyzer, build_default_detectors
from .models import AnalysisResult, FileResult, Issue, Severity

__all__ = [
    "__version__",
    "AnalyzerConfig",
    "ProjectAnalyzer",
    "build_default_detectors",
    "AnalysisResult",
    "FileResult",
    "Issue",
    "Severity",
]
