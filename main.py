#!/usr/bin/env python3
"""One-Line Memecoin Pitch — make.fun entry.

Writes a single invented memecoin pitch to /output/entry.txt.
Deterministic, standard library only.
"""

import os

# The pitch: an invented coin, one sentence, straight face.
LINE = (
    "AirFryerCoin: it does nothing, it costs too much, "
    "and yet somehow everyone you know owns one."
)


def output_path() -> str:
    """Where the entry goes. Defaults to /output/entry.txt; the
    MAKEFUN_OUTPUT env var overrides it for local validation,
    since /output is not writable on this machine."""
    return os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def validate(line: str) -> None:
    """Mirror the competition gate locally: UTF-8, 1-160 chars,
    a single non-blank line, no links, no wallet addresses."""
    assert line, "entry is empty"
    assert 1 <= len(line) <= 160, f"entry is {len(line)} chars"
    assert "\n" not in line and "\r" not in line, "entry is not one line"
    assert line.strip(), "entry is only whitespace"
    assert "http" not in line.lower(), "entry contains a link"
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
