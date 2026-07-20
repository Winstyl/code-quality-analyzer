# Changelog

All notable changes to this project are documented in this file. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [1.0.0] - 2025-01-01

### Added

- Recursive project analysis of Python source files.
- Detectors for: long functions/classes, large files, large parameter lists,
  too many local variables, high cyclomatic complexity, deeply nested loops,
  TODO/FIXME markers, unused imports, empty/bare except handlers, missing
  docstrings, and duplicate code blocks.
- Console, JSON, HTML, and Markdown reports.
- `argparse`-based CLI with `--path`, `--output`, `--json`, `--html`,
  `--markdown`, and `--exclude`.
- Pre-commit hooks (Black, Ruff), Dependabot, and a GitHub Actions workflow
  running lint, format checks, and tests across Python 3.11/3.12.
