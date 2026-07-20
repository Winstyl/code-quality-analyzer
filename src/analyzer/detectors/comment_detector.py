"""Comment checks: TODO/FIXME/HACK/XXX markers."""

from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import List

from ..models import Issue, Severity
from ..utils.ast_utils import extract_comments
from .base import Detector

_MARKER_RE = re.compile(r"\b(TODO|FIXME|HACK|XXX)\b", re.IGNORECASE)


class CommentDetector(Detector):
    """Reports leftover development markers in comments."""

    def detect(self, tree: ast.Module, source: str, path: Path) -> List[Issue]:
        issues: List[Issue] = []
        for lineno, text in extract_comments(source):
            match = _MARKER_RE.search(text)
            if match:
                issues.append(
                    Issue(
                        rule="todo-marker",
                        message=f"Development marker found: {match.group(1)}",
                        path=path,
                        line=lineno,
                        severity=Severity.INFO,
                        category="comments",
                    )
                )
        return issues
