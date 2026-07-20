"""Style checks: imports, exception handlers, and docstrings."""

from __future__ import annotations

import ast
from pathlib import Path
from typing import List, Set

from ..models import Issue, Severity
from .base import Detector


class StyleDetector(Detector):
    """Flags unused imports, empty/bare excepts, and missing docstrings."""

    def detect(self, tree: ast.Module, source: str, path: Path) -> List[Issue]:
        issues: List[Issue] = []
        issues.extend(self._check_unused_imports(tree, path))
        issues.extend(self._check_excepts(tree, path))
        issues.extend(self._check_docstrings(tree, path))
        return issues

    def _check_unused_imports(self, tree: ast.Module, path: Path) -> List[Issue]:
        bound: Set[str] = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    bound.add(alias.asname or alias.name.split(".")[0])
            elif isinstance(node, ast.ImportFrom):
                if node.module == "__future__":
                    continue
                for alias in node.names:
                    if alias.name == "*":
                        continue
                    bound.add(alias.asname or alias.name)

        used: Set[str] = {
            child.id
            for child in ast.walk(tree)
            if isinstance(child, ast.Name) and isinstance(child.ctx, ast.Load)
        }

        issues: List[Issue] = []
        for name in sorted(bound - used):
            issues.append(
                Issue(
                    rule="unused-import",
                    message=f"Import '{name}' is never used",
                    path=path,
                    line=1,
                    severity=Severity.WARNING,
                    category="style",
                )
            )
        return issues

    def _check_excepts(self, tree: ast.Module, path: Path) -> List[Issue]:
        issues: List[Issue] = []
        for node in ast.walk(tree):
            if not isinstance(node, ast.ExceptHandler):
                continue
            if node.type is None:
                issues.append(
                    Issue(
                        rule="bare-except",
                        message="Bare 'except:' clause catches all exceptions",
                        path=path,
                        line=node.lineno,
                        severity=Severity.ERROR,
                        category="style",
                    )
                )
            if self._is_empty(node.body):
                issues.append(
                    Issue(
                        rule="empty-except",
                        message="Empty except handler swallows an exception",
                        path=path,
                        line=node.lineno,
                        severity=Severity.WARNING,
                        category="style",
                    )
                )
        return issues

    @staticmethod
    def _is_empty(body: List[ast.stmt]) -> bool:
        if not body:
            return True
        # A single docstring or `pass` counts as empty.
        for stmt in body:
            if isinstance(stmt, ast.Pass):
                continue
            if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant):
                continue
            return False
        return True

    def _check_docstrings(self, tree: ast.Module, path: Path) -> List[Issue]:
        issues: List[Issue] = []
        if ast.get_docstring(tree) is None:
            issues.append(
                Issue(
                    rule="missing-docstring",
                    message="Module is missing a docstring",
                    path=path,
                    line=1,
                    severity=Severity.INFO,
                    category="style",
                )
            )
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                if ast.get_docstring(node) is None:
                    kind = type(node).__name__.lower()
                    issues.append(
                        Issue(
                            rule="missing-docstring",
                            message=(
                                f"{kind.capitalize()} '{node.name}' is missing "
                                f"a docstring"
                            ),
                            path=path,
                            line=node.lineno,
                            severity=Severity.INFO,
                            category="style",
                        )
                    )
        return issues
