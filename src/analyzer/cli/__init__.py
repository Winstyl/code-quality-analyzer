"""Command-line interface package."""

from .parser import build_parser
from .runner import main

__all__ = ["build_parser", "main"]
