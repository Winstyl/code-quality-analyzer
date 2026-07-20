"""Report generator interface."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..models import AnalysisResult


class ReportGenerator(ABC):
    """Renders an :class:`AnalysisResult` to a string or file."""

    extension: str = ""

    @abstractmethod
    def render(self, result: AnalysisResult) -> str:
        """Return the report as a string."""
        raise NotImplementedError

    def write(self, result: AnalysisResult, output_dir: Path, name: str) -> Path:
        """Write the report to ``output_dir/name.extension`` and return the path."""
        output_dir.mkdir(parents=True, exist_ok=True)
        path = output_dir / f"{name}{self.extension}"
        path.write_text(self.render(result), encoding="utf-8")
        return path
