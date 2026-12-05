"""Pettiest software moment: leaving should not need a password."""

import os
from pathlib import Path

# Revised: the loop is the joke - prove who you are just to stop
# hearing from them, then race a code already stale in the inbox.
# Ninety characters, comfortably inside the 140 cap.
LINE = (
    "The unsubscribe link demanded a login, then emailed a code "
    "that expired before it arrived."
)


def deliver(text: str) -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    print(LINE)
    deliver(LINE)
