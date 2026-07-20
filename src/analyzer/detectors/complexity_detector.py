"""Complexity checks: cyclomatic complexity and loop nesting depth."""

from __future__ import annotations

import ast
from pathlib import Path
from typing import List

from ..config import AnalyzerConfig
from ..models import Issue, Severity
from .base import Detector

# AST node types that each add one to cyclomatic complexity.
_BRANCH_NODES = (
    ast.If,
    ast.For,
    ast.AsyncFor,
    ast.While,
    ast.ExceptHandler,
    ast.With,
    ast.AsyncWith,
    ast.IfExp,
    ast.Assert,
    ast.comprehension,
)


class ComplexityDetector(Detector):
    """Estimates cyclomatic complexity and flags deeply nested loops."""

    def __init__(self, config: AnalyzerConfig) -> None:
        self.config = config

    def detect(self, tree: ast.Module, source: str, path: Path) -> List[Issue]:
        issues: List[Issue] = []
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                complexity = self._complexity(node)
                if complexity > self.config.max_cyclomatic_complexity:
                    issues.append(
                        Issue(
                            rule="high-complexity",
                            message=(
                                f"Function '{node.name}' has cyclomatic "
                                f"complexity {complexity} "
                                f"(max {self.config.max_cyclomatic_complexity})"
                            ),
                            path=path,
                            line=node.lineno,
                            severity=Severity.WARNING,
                            category="complexity",
                        )
                    )
                depth = self._max_loop_nesting(node, depth=0)
                if depth > self.config.max_loop_nesting:
                    issues.append(
                        Issue(
                            rule="deep-nesting",
                            message=(
                                f"Function '{node.name}' nests loops "
                                f"{depth} levels deep (max "
                                f"{self.config.max_loop_nesting})"
                            ),
                            path=path,
                            line=node.lineno,
                            severity=Severity.WARNING,
                            category="complexity",
                        )
                    )
        return issues

    def _complexity(self, node: ast.AST) -> int:
        score = 1
        for child in ast.walk(node):
            if isinstance(child, _BRANCH_NODES):
                score += 1
            elif isinstance(child, ast.BoolOp):
                # `and` / `or` add one branch per extra operand.
                score += len(child.values) - 1
        return score

    def _max_loop_nesting(self, node: ast.AST, depth: int) -> int:
        max_depth = depth
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.For, ast.AsyncFor, ast.While)):
                max_depth = max(max_depth, self._max_loop_nesting(child, depth + 1))
            else:
                max_depth = max(max_depth, self._max_loop_nesting(child, depth))
        return max_depth
