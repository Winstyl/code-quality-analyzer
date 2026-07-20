"""Simple duplicate-code detection across files.

The detector slides a fixed-size window over each file's normalised lines and
groups windows by hash. Any hash seen in at least ``duplicate_min_occurrences``
places is reported once per file occurrence.
"""

from __future__ import annotations

import hashlib
from collections import defaultdict
from pathlib import Path
from typing import Dict, List, Tuple

from ..config import AnalyzerConfig
from ..models import Issue, Severity
from .base import CrossFileDetector, FileInput


class DuplicateDetector(CrossFileDetector):
    """Finds repeated code blocks using a rolling line-window hash."""

    def __init__(self, config: AnalyzerConfig) -> None:
        self.config = config

    def detect(self, files: List[FileInput]) -> List[Issue]:
        block = self.config.duplicate_block_lines
        occurrences: Dict[str, List[Tuple[Path, int]]] = defaultdict(list)

        for file_input in files:
            lines = file_input.source.splitlines()
            for start in range(0, len(lines) - block + 1):
                window = tuple(line.strip() for line in lines[start : start + block])
                if not any(window):
                    continue
                digest = hashlib.md5("\n".join(window).encode("utf-8")).hexdigest()
                occurrences[digest].append((file_input.path, start + 1))

        issues: List[Issue] = []
        for places in occurrences.values():
            if len(places) < self.config.duplicate_min_occurrences:
                continue
            # Emit one issue per non-overlapping occurrence within each file so
            # that identical files don't produce a report for every window.
            last_line_per_path: dict = {}
            for path, line in sorted(places):
                last = last_line_per_path.get(path, -block)
                if line <= last + block:
                    continue
                last_line_per_path[path] = line
                issues.append(
                    Issue(
                        rule="duplicate-code",
                        message=(
                            f"Duplicate block of {block} lines "
                            f"(seen {len(places)} times)"
                        ),
                        path=path,
                        line=line,
                        severity=Severity.WARNING,
                        category="duplication",
                    )
                )
        return issues
