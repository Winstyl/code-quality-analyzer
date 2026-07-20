"""Command-line argument definitions."""

from __future__ import annotations

import argparse
from pathlib import Path


def build_parser() -> argparse.ArgumentParser:
    """Construct the argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        prog="code-quality-analyzer",
        description="Analyze a Python project and report code quality issues.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--path",
        type=Path,
        required=True,
        help="Path to the Python project to analyze",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("reports"),
        help="Directory where report files are written",
    )
    parser.add_argument("--json", action="store_true", help="Write a JSON report")
    parser.add_argument("--html", action="store_true", help="Write an HTML report")
    parser.add_argument(
        "--markdown", action="store_true", help="Write a Markdown report"
    )
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        metavar="NAME",
        help="Directory/file name to exclude (repeatable)",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable debug logging"
    )
    return parser
