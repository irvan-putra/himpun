"""Each tool runs the way the workflow runs it: as a script.

These cover the `if __name__ == "__main__"` line, which decides whether the
workflow's command does anything at all, and they run in this process so the
coverage gate sees it.
"""

import runpy
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_the_page_checks_run_and_pass_on_this_repository(monkeypatch, capsys):
    for script, expected in (
        ("tools/check_titles.py", "without a title"),
        ("tools/check_size.py", "page(s) measured"),
        ("tools/check_links.py", "link(s) checked"),
    ):
        monkeypatch.setattr(sys, "argv", [str(ROOT / script)])
        try:
            runpy.run_path(str(ROOT / script), run_name="__main__")
        except SystemExit as stop:
            assert stop.code in (0, None)
        assert expected in capsys.readouterr().out
