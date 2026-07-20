"""Filesystem helpers for discovering Python sources."""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, List, Sequence


def discover_python_files(root: Path, excludes: Sequence[str] = ()) -> List[Path]:
    """Return every ``.py`` file under ``root``, skipping excluded paths.

    ``excludes`` are matched against path parts (directory or file names) so
    callers can pass simple names like ``"tests"`` or ``".venv"``.
    """
    root = root.resolve()
    excluded = set(excludes)
    found: List[Path] = []
    for path in sorted(root.rglob("*.py")):
        if any(part in excluded for part in path.relative_to(root).parts):
            continue
        if path.name in excluded:
            continue
        found.append(path)
    return found


def read_source(path: Path) -> str:
    """Read a source file as text, tolerating unknown encodings."""
    return path.read_text(encoding="utf-8", errors="replace")


def iter_excludes(base_excludes: Iterable[str], extra: Sequence[str]) -> List[str]:
    """Combine default and caller-provided exclude names."""
    return list(base_excludes) + list(extra)
