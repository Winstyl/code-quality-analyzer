"""Tests for AST helper functions."""

from __future__ import annotations

import ast

from analyzer.utils.ast_utils import (
    count_parameters,
    extract_comments,
    function_line_span,
    local_variable_names,
)


def _func(source: str) -> ast.FunctionDef:
    return ast.parse(source).body[0]


def test_function_line_span():
    node = _func("def f():\n    a = 1\n    b = 2\n")
    assert function_line_span(node) == 3


def test_count_parameters_includes_variadic():
    node = _func("def f(a, b, *args, c=1, **kwargs):\n    pass\n")
    assert count_parameters(node) == 5


def test_local_variable_names_excludes_nested_defs():
    source = (
        "def f():\n" "    a = 1\n" "    def g():\n" "        b = 2\n" "    return a\n"
    )
    names = local_variable_names(_func(source))
    assert "a" in names
    assert "b" not in names  # belongs to nested function
    assert "g" not in names  # function name is not a local var here


def test_extract_comments_finds_hash_comments():
    source = "x = 1  # inline\n# standalone\n"
    comments = extract_comments(source)
    texts = [text for _, text in comments]
    assert any("inline" in t for t in texts)
    assert any("standalone" in t for t in texts)
