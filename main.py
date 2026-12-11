#!/usr/bin/env python3
"""make.fun entry: an error message for real life.

The program carries one line — software flatly reporting that a human's
social battery hit its limit after a single phone call — from this file
to entry.txt, where the harness reads it.
"""
import os
from pathlib import Path

# The error: one phone call was apparently the whole daily quota, and
# the suggested fix (do not refresh) helps nobody, as intended.
LINE = "ERR_SOCIAL_BATTERY_LOW: capacity reached after one (1) phone call; further conversation queued until tomorrow, please do not refresh."


def report_error(text, folder):
    """Save the error line as folder/entry.txt with mode 0644."""
    # The bounty gate: one sentence, 1-180 characters, max 25 words.
    assert 1 <= len(text) <= 180, "line must be 1-180 characters"
    assert text.strip(), "line must not be whitespace only"
    assert "\n" not in text, "line must be a single line"
    assert len(text.split()) <= 25, "line must be at most 25 words"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def main():
    # The harness sets MAKEFUN_OUTPUT_DIR to /output; running it by hand
    # without the variable still lands the line in /output/entry.txt.
    out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    report_error(LINE, out_folder)


if __name__ == "__main__":
    main()
