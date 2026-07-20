# Configuration

Thresholds live in `analyzer/config.py` as a frozen `AnalyzerConfig` dataclass.
All values can be overridden by constructing `AnalyzerConfig(...)` with your own
limits before calling `build_default_detectors`.

| Option | Default | Meaning |
| --- | --- | --- |
| `max_function_lines` | 50 | Flag functions longer than this (lines). |
| `max_class_lines` | 200 | Flag classes longer than this (lines). |
| `max_file_lines` | 500 | Flag files longer than this (lines). |
| `max_parameters` | 5 | Flag functions with more parameters. |
| `max_local_variables` | 12 | Flag functions with more local variables. |
| `max_cyclomatic_complexity` | 10 | Flag functions above this complexity. |
| `max_loop_nesting` | 3 | Flag functions nesting loops this deep. |
| `duplicate_block_lines` | 6 | Size of the sliding window for duplicates. |
| `duplicate_min_occurrences` | 2 | Minimum repeats before reporting a block. |
| `default_excludes` | see source | Directory/file names skipped during discovery. |

## Excluding paths

Pass `--exclude NAME` (repeatable) to skip extra directories or files by name.
The `default_excludes` set (`.git`, `__pycache__`, `.venv`, etc.) is always
applied.
