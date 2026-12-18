#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work (make.fun entry).

One line, at most 160 characters, written to /output/entry.txt and
nothing else: no trailing newline, no second line, no preamble.
Before writing, the program proves the line passes the competition's
own gate (UTF-8 text of 1 to 500 characters, not only whitespace) and
the brief's form (one line, 160 characters at most), and dies loudly
instead of shipping a line that would fail.

The line is framed as the store listing for BossBlamer, an app that
writes the excuse for you: the benefit lands in the first clause, the
proof is concrete (boss-proof, tested line by line), and it closes
with the download invitation and the punchline. Revised from a draft
that said "craft" (the app writes it, not you) and ended "be late
like a professional" — cut to "like a pro" for the harder stop.
Picked from 25 candidates by sliced head-to-head comparison: excuse
humor, listing voice, benefit clarity, concreteness, fresh close.
"""

import os
import sys

MAX_CHARS = 160
GATE_MAX_CHARS = 500

LINE = (
    "BossBlamer writes the funniest excuse for being late to work "
    "— boss-proof, tested line by line so it lands. "
    "Download today and be late like a pro."
)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def gate_failures(text):
    """Every way the line could fail the gate or the brief, as messages."""
    failures = []
    if not text or not text.strip():
        failures.append("entry must not be empty or only whitespace")
    if text != text.strip():
        failures.append("entry must have no surrounding whitespace")
    if len(text) > MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char brief" % (len(text), MAX_CHARS)
        )
    if len(text) > GATE_MAX_CHARS:
        failures.append(
            "entry is %d chars, over the %d-char gate" % (len(text), GATE_MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        failures.append("entry must be exactly one line")
    if any(ord(ch) < 32 for ch in text):
        failures.append("entry must contain no control characters")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry must be valid UTF-8 text")
    return failures


def main():
    failures = gate_failures(LINE)
    if failures:
        sys.exit("; ".join(failures))
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
