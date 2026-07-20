"""Top-level orchestration of the analysis pipeline."""

from __future__ import annotations

import ast
import logging
import time
from pathlib import Path
from typing import List, Sequence, Tuple

from .config import AnalyzerConfig
from .detectors import (
    CommentDetector,
    ComplexityDetector,
    CrossFileDetector,
    Detector,
    DuplicateDetector,
    FileInput,
    SizeDetector,
    StyleDetector,
)
from .models import AnalysisResult, FileResult
from .utils.filesystem import discover_python_files, read_source

logger = logging.getLogger(__name__)


def build_default_detectors(
    config: AnalyzerConfig,
) -> Tuple[List[Detector], List[CrossFileDetector]]:
    """Return the standard detector set for a given configuration."""
    per_file: List[Detector] = [
        SizeDetector(config),
        ComplexityDetector(config),
        CommentDetector(),
        StyleDetector(),
    ]
    cross_file: List[CrossFileDetector] = [DuplicateDetector(config)]
    return per_file, cross_file


class ProjectAnalyzer:
    """Discovers Python files and runs every detector against them."""

    def __init__(
        self,
        config: AnalyzerConfig,
        detectors: Sequence[Detector],
        cross_file_detectors: Sequence[CrossFileDetector],
    ) -> None:
        self.config = config
        self.detectors = list(detectors)
        self.cross_file_detectors = list(cross_file_detectors)

    def analyze(self, root: Path, excludes: Sequence[str] = ()) -> AnalysisResult:
        start = time.perf_counter()
        root = root.resolve()
        paths = discover_python_files(root, list(excludes))
        results: dict = {}
        analyzed = 0

        file_inputs: List[FileInput] = []
        for path in paths:
            source = read_source(path)
            file_inputs.append(FileInput(path, source))
            try:
                tree = ast.parse(source, filename=str(path))
            except SyntaxError as exc:
                logger.error("Skipping %s: syntax error (%s)", path, exc)
                results[path] = FileResult(path, len(source.splitlines()), [])
                continue
            analyzed += 1
            issues: List = []
            for detector in self.detectors:
                issues.extend(detector.detect(tree, source, path))
            results[path] = FileResult(path, len(source.splitlines()), issues)

        for detector in self.cross_file_detectors:
            for issue in detector.detect(file_inputs):
                results[issue.path].issues.append(issue)

        elapsed = time.perf_counter() - start
        return AnalysisResult(
            root=root,
            files=list(results.values()),
            analyzed_files=analyzed,
            scan_time_seconds=elapsed,
        )
