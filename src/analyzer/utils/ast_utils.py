"""Small AST helpers shared by the detectors."""

from __future__ import annotations

import ast
import io
import tokenize
from typing import List


def function_line_span(node: ast.AST) -> int:
    """Number of source lines a node spans (inclusive)."""
    if node.end_lineno is None or node.lineno is None:
        return 0
    return node.end_lineno - node.lineno + 1


def count_parameters(node: ast.FunctionDef) -> int:
    """Total parameter count including variadic args."""
    args = node.args
    total = len(args.posonlyargs) + len(args.args) + len(args.kwonlyargs)
    if args.vararg is not None:
        total += 1
    if args.kwarg is not None:
        total += 1
    return total


def local_variable_names(node: ast.FunctionDef) -> set:
    """Distinct names bound somewhere inside a function body.

    Names bound inside nested functions or classes are excluded, mirroring the
    lexical scope of the analysed function.
    """
    names: set = set()
    scope_boundaries = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)

    def _visit(child: ast.AST, depth: int) -> None:
        if (
            isinstance(child, ast.Name)
            and isinstance(child.ctx, ast.Store)
            and depth == 0
        ):
            names.add(child.id)
        for sub in ast.iter_child_nodes(child):
            new_depth = depth + 1 if isinstance(sub, scope_boundaries) else depth
            _visit(sub, new_depth)

    _visit(node, 0)
    # Parameters are local variables too.
    for arg in node.args.posonlyargs + node.args.args + node.args.kwonlyargs:
        names.add(arg.arg)
    if node.args.vararg:
        names.add(node.args.vararg.arg)
    if node.args.kwarg:
        names.add(node.args.kwarg.arg)
    return names


def extract_comments(source: str) -> List[tuple]:
    """Return ``(lineno, text)`` for every comment token in ``source``."""
    comments: List[tuple] = []
    try:
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        for tok in tokens:
            if tok.type == tokenize.COMMENT:
                comments.append((tok.start[0], tok.string))
    except Exception:
        # Fall back to a line-based scan for malformed sources.
        for index, line in enumerate(source.splitlines(), start=1):
            stripped = line.strip()
            if stripped.startswith("#"):
                comments.append((index, stripped))
    return comments
