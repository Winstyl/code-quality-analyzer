"""Configurable thresholds for every detector.

Centralising limits keeps detectors small and makes tuning a single-file change.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AnalyzerConfig:
    """Tunable limits used by the detectors."""

    max_function_lines: int = 50
    max_class_lines: int = 200
    max_file_lines: int = 500
    max_parameters: int = 5
    max_local_variables: int = 12
    max_cyclomatic_complexity: int = 10
    max_loop_nesting: int = 3
    duplicate_block_lines: int = 6
    duplicate_min_occurrences: int = 2

    # Directories and files skipped by default during discovery.
    default_excludes: tuple = (
        ".git",
        "__pycache__",
        ".venv",
        "venv",
        "env",
        "node_modules",
        "build",
        "dist",
        ".tox",
        ".mypy_cache",
        ".pytest_cache",
        ".ruff_cache",
    )
