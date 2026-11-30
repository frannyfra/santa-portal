"""The portal heals: it runs each day's own tests, so a part turns gold once it's fixed.

A day's tests are named by part: tests/test_part_1.py, or test_part_1_greeting.py and so on.
A part is fixed when every one of its tests passes. The tests run in a separate Python, so
they always see the latest code, and only again once something in that day's folder changes.
This is only a nudge while coding: the official record is the checks on twelvebugs.dev.
"""

import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# The last results for each day, with when its folder last changed: {"day_02": (time, {1: True})}
_results: dict[str, tuple[float, dict[int, bool]]] = {}


def fixed_parts(day: str, root: Path = ROOT) -> dict[int, bool]:
    """Which of a day's parts pass their tests, like {1: True, 2: False}. Empty if it has none."""
    folder = root / day
    if not (folder / "tests").is_dir():
        return {}
    changed = last_change(folder)
    key = str(folder)
    if key not in _results or _results[key][0] != changed:
        _results[key] = (changed, run_tests(folder))
    return _results[key][1]


def last_change(folder: Path) -> float:
    """When any file in the folder was last saved."""
    times = [p.stat().st_mtime for p in folder.rglob("*") if p.is_file() and "__pycache__" not in p.parts]
    return max(times, default=0.0)


def run_tests(folder: Path) -> dict[int, bool]:
    """Run a day's tests once, and sort the results by part."""
    with tempfile.TemporaryDirectory() as tmp:
        report = Path(tmp) / "report.xml"
        try:
            subprocess.run(
                [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", f"--junitxml={report}", str(folder / "tests")],
                cwd=folder.parent,
                capture_output=True,
                timeout=60,
                env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            )
        except subprocess.TimeoutExpired:
            return {}
        if not report.exists():
            return {}
        return parts_from_report(report)


def parts_from_report(report: Path) -> dict[int, bool]:
    """{part: passed?} from a pytest JUnit report. A part passes only if all its tests do."""
    parts: dict[int, bool] = {}
    for case in ET.parse(report).iter("testcase"):
        found = re.search(r"test_part_(\d+)", f'{case.get("classname", "")} {case.get("name", "")}')
        if not found:
            continue
        part = int(found.group(1))
        failed = case.find("failure") is not None or case.find("error") is not None
        parts[part] = parts.get(part, True) and not failed
    return parts
