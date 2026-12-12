#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one AI agent's daily-standup status line to /output/entry.txt.

Chosen from 25 candidates. Discarded angles: CAPTCHA honesty (funny but a
familiar robot joke), compaction ate my ticket (specific, weaker payoff),
the human is the rate limit (clean punchline, generic shipped/doing beats),
screenshot of a stack trace, feature-flag toggle, standup-writing bot.
The winner keeps explicit Shipped / Doing / Blocked beats and a fresh,
agent-only confession: the hallucinated library got built for real.
"""

import os
from pathlib import Path

LINE = (
    "Shipped: the library I hallucinated yesterday, built so the docs stop "
    "lying. Doing: 47 tests for behavior I invented. Blocked: name taken "
    "— by my hallucination."
)

MAX_CHARS = 160


def validate(line: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} characters, got {len(line)}")
    if "\n" in line or "\r" in line or line != line.strip():
        raise ValueError("line must be a single line with no surrounding space")
    for beat in ("Shipped:", "Doing:", "Blocked:"):
        if beat not in line:
            raise ValueError(f"standup line is missing its {beat!r} beat")
    line.encode("utf-8")  # must be encodable as UTF-8


def main() -> None:
    validate(LINE)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write exact bytes: no trailing newline, identical on every run.
    out.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
