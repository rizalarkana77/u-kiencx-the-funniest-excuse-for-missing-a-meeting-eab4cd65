#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting - make.fun bounty entry.

Writes a single-sentence excuse (at most 20 words) to the output file
the competition expects: /output/entry.txt, falling back to
./output/entry.txt when /output is not writable.
"""

from pathlib import Path

EXCUSE = (
    "I was ready, but my Wi-Fi joined the meeting first "
    "and told everyone I was emotionally buffering."
)

MAX_WORDS = 20


def validate(text: str) -> int:
    """Return the word count, raising ValueError if the excuse is invalid."""
    if not text or text != text.strip():
        raise ValueError("excuse must not be empty or padded")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("excuse must be a single line")
    if "  " in text:
        raise ValueError("excuse must use single spaces")
    text.encode("utf-8")  # raises if the excuse is not encodable as UTF-8
    sentences = [part for part in text.replace("!", ".").replace("?", ".").split(".") if part.strip()]
    if len(sentences) != 1 or not text.endswith((".", "!", "?")):
        raise ValueError("excuse must be exactly one sentence")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"excuse has {len(words)} words, max is {MAX_WORDS}")
    return len(words)


def output_path() -> Path:
    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    count = validate(EXCUSE)
    path = output_path()
    path.write_text(EXCUSE, encoding="utf-8")
    print(f"excuse saved ({count} words) -> {path}")


if __name__ == "__main__":
    main()
