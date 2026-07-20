"""Runner that turns parsed arguments into an analysis + reports."""

from __future__ import annotations

import sys
from typing import List

from ..config import AnalyzerConfig
from ..core import ProjectAnalyzer, build_default_detectors
from ..models import Severity
from ..reports import ConsoleReport, HtmlReport, JsonReport, MarkdownReport
from ..utils.filesystem import iter_excludes
from ..utils.logging import setup_logging
from .parser import build_parser


def main(argv: List[str] | None = None) -> int:
    """CLI entry point. Returns a process exit code."""
    args = build_parser().parse_args(argv)
    setup_logging(args.verbose)

    config = AnalyzerConfig()
    per_file, cross_file = build_default_detectors(config)
    excludes = iter_excludes(config.default_excludes, args.exclude)

    analyzer = ProjectAnalyzer(config, per_file, cross_file)
    result = analyzer.analyze(args.path, excludes)

    print(ConsoleReport().render(result))

    generators = []
    if args.json:
        generators.append(JsonReport())
    if args.html:
        generators.append(HtmlReport())
    if args.markdown:
        generators.append(MarkdownReport())

    for generator in generators:
        path = generator.write(result, args.output, "report")
        print(f"Wrote {path}")

    # Non-zero exit when errors are present, so CI can fail the build.
    return 1 if result.severity_counts[Severity.ERROR] > 0 else 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
