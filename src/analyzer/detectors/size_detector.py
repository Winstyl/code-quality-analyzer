"""Size and structure checks: long functions/classes, params, local vars."""

from __future__ import annotations

import ast
from pathlib import Path
from typing import List

from ..config import AnalyzerConfig
from ..models import Issue, Severity
from ..utils.ast_utils import (
    count_parameters,
    function_line_span,
    local_variable_names,
)
from .base import Detector


class SizeDetector(Detector):
    """Flags functions/classes that are too long or take too many arguments."""

    def __init__(self, config: AnalyzerConfig) -> None:
        self.config = config

    def detect(self, tree: ast.Module, source: str, path: Path) -> List[Issue]:
        issues: List[Issue] = []
        self._check_file(source, path, issues)
        self._check_functions(tree, path, issues)
        self._check_classes(tree, path, issues)
        return issues

    def _check_file(self, source: str, path: Path, issues: List[Issue]) -> None:
        line_count = len(source.splitlines())
        if line_count > self.config.max_file_lines:
            issues.append(
                Issue(
                    rule="large-file",
                    message=(
                        f"File has {line_count} lines "
                        f"(max {self.config.max_file_lines})"
                    ),
                    path=path,
                    line=1,
                    severity=Severity.WARNING,
                    category="size",
                )
            )

    def _check_functions(
        self, tree: ast.Module, path: Path, issues: List[Issue]
    ) -> None:
        for node in ast.walk(tree):
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            span = function_line_span(node)
            if span > self.config.max_function_lines:
                issues.append(
                    Issue(
                        rule="long-function",
                        message=(
                            f"Function '{node.name}' is {span} lines "
                            f"(max {self.config.max_function_lines})"
                        ),
                        path=path,
                        line=node.lineno,
                        severity=Severity.WARNING,
                        category="size",
                    )
                )
            params = count_parameters(node)
            if params > self.config.max_parameters:
                issues.append(
                    Issue(
                        rule="too-many-parameters",
                        message=(
                            f"Function '{node.name}' has {params} parameters "
                            f"(max {self.config.max_parameters})"
                        ),
                        path=path,
                        line=node.lineno,
                        severity=Severity.WARNING,
                        category="size",
                    )
                )
            locals_count = len(local_variable_names(node))
            if locals_count > self.config.max_local_variables:
                issues.append(
                    Issue(
                        rule="too-many-locals",
                        message=(
                            f"Function '{node.name}' has {locals_count} local "
                            f"variables (max {self.config.max_local_variables})"
                        ),
                        path=path,
                        line=node.lineno,
                        severity=Severity.WARNING,
                        category="size",
                    )
                )

    def _check_classes(self, tree: ast.Module, path: Path, issues: List[Issue]) -> None:
        for node in ast.walk(tree):
            if not isinstance(node, ast.ClassDef):
                continue
            span = function_line_span(node)
            if span > self.config.max_class_lines:
                issues.append(
                    Issue(
                        rule="long-class",
                        message=(
                            f"Class '{node.name}' is {span} lines "
                            f"(max {self.config.max_class_lines})"
                        ),
                        path=path,
                        line=node.lineno,
                        severity=Severity.WARNING,
                        category="size",
                    )
                )
