# Code Quality Analyzer

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![CI](https://github.com/Winstyl/code-quality-analyzer/actions/workflows/python.yml/badge.svg)](https://github.com/Winstyl/code-quality-analyzer/actions/workflows/python.yml)
[![Coverage](https://img.shields.io/badge/coverage-90%25-brightgreen.svg)](https://github.com/Winstyl/code-quality-analyzer)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Ruff](https://img.shields.io/endpoints.svg?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

A lightweight, dependency-free static analysis tool that inspects a Python
project and produces a code-quality report. It parses source with the standard
library `ast` module, so it **never executes** the code it analyzes.

## Features

- Recursively analyzes an entire Python project.
- Detects 13 issue categories (see below).
- Produces a console summary plus JSON, HTML, and Markdown reports.
- Zero runtime dependencies (pure standard library).
- Fully typed, PEP 8 compliant, and tested with ≥90% coverage.

## Detected issues

| Rule | Category | Default severity |
| --- | --- | --- |
| `long-function` | size | warning |
| `long-class` | size | warning |
| `large-file` | size | warning |
| `too-many-parameters` | size | warning |
| `too-many-locals` | size | warning |
| `high-complexity` | complexity | warning |
| `deep-nesting` | complexity | warning |
| `todo-marker` | comments | info |
| `unused-import` | style | warning |
| `empty-except` | style | warning |
| `bare-except` | style | error |
| `missing-docstring` | style | info |
| `duplicate-code` | duplication | warning |

## Installation

```bash
pip install code-quality-analyzer
# or, for development:
git clone https://github.com/Winstyl/code-quality-analyzer.git
cd code-quality-analyzer
python -m venv venv && source venv/bin/activate
pip install -e .
```

## Usage

```bash
code-quality-analyzer --path ./my_project --json --html --markdown --output reports
```

| Option | Description |
| --- | --- |
| `--path` | Path to the Python project (required). |
| `--output` | Directory for report files (default `reports`). |
| `--json` | Write `report.json`. |
| `--html` | Write `report.html`. |
| `--markdown` | Write `report.md`. |
| `--exclude NAME` | Skip a directory/file by name (repeatable). |
| `-v/--verbose` | Enable debug logging. |

The process exits with code `1` when any `error`-severity issue is found, so it
can fail a CI build.

## Example output

Console summary:

```
============================================================
Code Quality Analyzer — Summary
============================================================
Target: /home/user/my_project
Files analyzed: 3
Scan time: 0.042s
Issues: 2 info, 9 warning, 1 error
By rule:
  bare-except           1
  too-many-parameters    1
  deep-nesting          1
  duplicate-code        2
  ...
============================================================
```

A sample `examples/bad_project` is included; run the analyzer against it to see
a full report, and see `examples/sample_reports/` for rendered examples.

## Architecture

```mermaid
flowchart TD
    CLI[cli/runner.py] --> Core[core.py: ProjectAnalyzer]
    CLI --> Parser[cli/parser.py]
    Core --> Discover[utils/filesystem.py]
    Core --> Detectors[detectors/*]
    Detectors --> AST[utils/ast_utils.py]
    Detectors --> Config[config.py]
    Core --> Reports[reports/*]
    Reports --> Console[Console]
    Reports --> JSON[JSON]
    Reports --> HTML[HTML]
    Reports --> MD[Markdown]
```

Package layout:

```
src/analyzer/
├── __init__.py
├── config.py          # tunable thresholds
├── core.py            # ProjectAnalyzer orchestrator
├── models.py          # Issue / FileResult / AnalysisResult
├── cli/
│   ├── parser.py      # argparse definition
│   └── runner.py      # wiring + exit codes
├── detectors/
│   ├── base.py        # Detector / CrossFileDetector interfaces
│   ├── size_detector.py
│   ├── complexity_detector.py
│   ├── comment_detector.py
│   ├── style_detector.py
│   └── duplicate_detector.py
├── reports/
│   ├── base.py        # ReportGenerator interface
│   ├── console.py
│   ├── json_report.py
│   ├── html_report.py
│   └── markdown_report.py
└── utils/
    ├── ast_utils.py
    ├── filesystem.py
    └── logging.py
```

## Future improvements

- Configurable thresholds via a config file.
- Per-file suppressions / `# noqa`-style ignores.
- Type-annotation coverage checks.
- SARIF output for GitHub code-scanning integration.
- Plugin API for third-party detectors.

## License

[MIT](LICENSE) © 2025 Winstyl.
