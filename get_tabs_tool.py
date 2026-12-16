#!/usr/bin/env python3
"""Print the title and URL of every open Safari tab as JSON."""

import json
import subprocess
import sys
from pathlib import Path
from typing import TypedDict

SCRIPT_PATH = Path(__file__).with_name("get_tabs.applescript")

# Must match the separators in get_tabs.applescript.
UNIT_SEPARATOR = "\x1f"
RECORD_SEPARATOR = "\x1e"


class TabData(TypedDict):
    title: str
    url: str


def parse_tabs(output: str) -> list[TabData]:
    """Turn the AppleScript output into a list of tabs."""
    tabs: list[TabData] = []
    for record in output.split(RECORD_SEPARATOR):
        title, separator, url = record.partition(UNIT_SEPARATOR)
        if separator:
            tabs.append({"title": title, "url": url})
    return tabs


def fetch_safari_tabs() -> list[TabData]:
    """Ask Safari for its open tabs. Returns an empty list if Safari is not running."""
    result = subprocess.run(
        ["osascript", str(SCRIPT_PATH)], capture_output=True, text=True, check=True
    )
    return parse_tabs(result.stdout)


def main() -> int:
    try:
        tabs = fetch_safari_tabs()
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        error = {"error": type(e).__name__, "message": str(e)}
        if isinstance(e, subprocess.CalledProcessError):
            error["stderr"] = e.stderr
        print(json.dumps(error), file=sys.stderr)
        return 1
    print(json.dumps(tabs, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
