#!/usr/bin/env python3
"""Write one funny excuse for missing an important meeting.

The employee does not admit forgetting. Instead, the absence is
reframed as a deliberate surprise audit of whether the team would
notice one empty chair.
"""

import sys
from pathlib import Path

EXCUSE = (
    "I didn't miss the meeting; I was running a surprise audit "
    "to see if anyone would notice I wasn't there."
)
MAX_WORDS = 20
ENDINGS = (".", "!", "?")


def validate(text):
    """Raise ValueError unless text is one sentence of at most 20 words."""
    problems = []
    if not text:
        problems.append("excuse is empty")
    if text != text.strip():
        problems.append("excuse has padding at an edge")
    if "\n" in text or "\r" in text:
        problems.append("excuse spans more than one line")
    words = text.split()
    if len(words) > MAX_WORDS:
        problems.append(f"excuse has {len(words)} words, cap is {MAX_WORDS}")
    ending_count = sum(text.count(mark) for mark in ENDINGS)
    if ending_count != 1:
        problems.append("excuse must be exactly one sentence")
    if not text.endswith(ENDINGS):
        problems.append("excuse must end with . ! or ?")
    if problems:
        raise ValueError("; ".join(problems))
    text.encode("utf-8")
    return text


def destination():
    """Prefer /output/entry.txt, falling back to ./output/entry.txt."""
    sandbox = Path("/output")
    try:
        sandbox.mkdir(parents=True, exist_ok=True)
        probe = sandbox / ".write-probe"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return sandbox / "entry.txt"
    except OSError:
        local = Path.cwd() / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def run():
    excuse = validate(EXCUSE)
    target = destination()
    target.write_text(excuse, encoding="utf-8")
    print(f"excuse saved ({len(excuse.split())} words) -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
