"""Detector interfaces (SOLID: open for extension, closed for modification)."""

from __future__ import annotations

import ast
from abc import ABC, abstractmethod
from pathlib import Path
from typing import List

from ..models import Issue


class Detector(ABC):
    """Analyses a single parsed module and returns issues."""

    @abstractmethod
    def detect(self, tree: ast.Module, source: str, path: Path) -> List[Issue]:
        """Run the check against one file's AST and source text."""
        raise NotImplementedError


class CrossFileDetector(ABC):
    """Analyses multiple files together (e.g. duplicate detection)."""

    @abstractmethod
    def detect(self, files: List["FileInput"]) -> List[Issue]:
        """Run a whole-project check and return issues tagged by file."""
        raise NotImplementedError


class FileInput:
    """A source file handed to cross-file detectors."""

    def __init__(self, path: Path, source: str) -> None:
        self.path = path
        self.source = source
