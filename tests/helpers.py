"""Shared helpers for the test suite."""

from __future__ import annotations

import ast
from pathlib import Path
from typing import List

from analyzer.detectors.base import Detector
from analyzer.models import Issue


def run_detector(
    detector: Detector, source: str, path: Path | None = None
) -> List[Issue]:
    """Parse ``source`` and run a single detector, returning its issues."""
    if path is None:
        path = Path("sample.py")
    tree = ast.parse(source, filename=str(path))
    return detector.detect(tree, source, path)
