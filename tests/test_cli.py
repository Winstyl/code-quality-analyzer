"""Tests for the CLI runner."""

from __future__ import annotations

from pathlib import Path

from analyzer.cli.runner import main


def test_cli_clean_project_returns_zero(tmp_path: Path, capsys):
    (tmp_path / "good.py").write_text(
        "'''mod'''\n\ndef f():\n    '''ok'''\n    return 1\n"
    )
    code = main(["--path", str(tmp_path)])
    assert code == 0
    out = capsys.readouterr().out
    assert "Files analyzed: 1" in out


def test_cli_writes_reports(tmp_path: Path):
    target = tmp_path / "proj"
    target.mkdir()
    (target / "good.py").write_text("x = 1\n")
    out_dir = tmp_path / "out"
    code = main(
        [
            "--path",
            str(target),
            "--json",
            "--html",
            "--markdown",
            "--output",
            str(out_dir),
        ]
    )
    assert code == 0
    assert (out_dir / "report.json").exists()
    assert (out_dir / "report.html").exists()
    assert (out_dir / "report.md").exists()


def test_cli_error_exit_code(tmp_path: Path):
    (tmp_path / "bad.py").write_text("try:\n    pass\nexcept:\n    pass\n")
    assert main(["--path", str(tmp_path)]) == 1


def test_cli_exclude_option(tmp_path: Path, capsys):
    (tmp_path / "skip.py").write_text("import os\n")
    main(["--path", str(tmp_path), "--exclude", "skip.py"])
    out = capsys.readouterr().out
    assert "skip.py" not in out
