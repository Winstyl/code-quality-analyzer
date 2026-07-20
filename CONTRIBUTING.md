# Contributing

Thanks for helping improve the Code Quality Analyzer!

## Development setup

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements-dev.txt
pip install -e .
```

## Before opening a pull request

```bash
black --check src tests
ruff check src tests
pytest --cov=analyzer --cov-fail-under=90
```

- Add or update tests for any behaviour you change.
- Keep detectors small and single-purpose; implement the `Detector` (or
  `CrossFileDetector`) interface.
- Use type hints everywhere and follow PEP 8.
- Log with the module-level `logger`; avoid `print()` in library code.

## Adding a new detector

1. Create a class in `src/analyzer/detectors/` implementing `Detector.detect`.
2. Register it in `build_default_detectors` in `src/analyzer/core.py`.
3. Add unit tests under `tests/`.

## Code of Conduct

By participating you agree to the [Code of Conduct](CODE_OF_CONDUCT.md).
