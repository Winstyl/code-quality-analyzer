# Examples

This directory contains demo data for the Code Quality Analyzer.

- `bad_project/` — a deliberately low-quality module that triggers many
  detectors (bare except, TODO marker, unused imports, missing docstrings,
  duplicate code blocks, too many parameters, and nested loops).
- `sample_reports/` — the JSON, HTML, and Markdown reports produced by running:

  ```bash
  code-quality-analyzer --path examples/bad_project \
      --json --html --markdown --output examples/sample_reports
  ```

Use `bad_project` as a quick smoke test when developing new detectors.
