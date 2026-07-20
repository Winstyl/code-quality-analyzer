"""Tests for the comment marker detector."""

from __future__ import annotations

from unittest.mock import patch

from analyzer.detectors.comment_detector import CommentDetector
from analyzer.utils.ast_utils import extract_comments
from helpers import run_detector


def test_todo_marker_found():
    source = "def f():\n    # TODO: refactor this\n    return 1\n"
    issues = run_detector(CommentDetector(), source)
    assert len(issues) == 1
    assert issues[0].rule == "todo-marker"
    assert issues[0].severity.value == "info"


def test_fixme_marker_found():
    source = "# FIXME something is broken\nx = 1\n"
    issues = run_detector(CommentDetector(), source)
    assert any(i.message for i in issues)


def test_no_marker():
    source = "def f():\n    return 1\n"
    assert run_detector(CommentDetector(), source) == []


def test_extract_comments_fallback_on_tokenize_error():
    source = "# TODO fallback path\nx = 1\n"
    with patch(
        "analyzer.utils.ast_utils.tokenize.generate_tokens",
        side_effect=Exception("boom"),
    ):
        comments = extract_comments(source)
    assert any("TODO" in text for _, text in comments)
