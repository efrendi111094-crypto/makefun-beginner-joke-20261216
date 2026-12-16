#!/usr/bin/env python3
"""One-Liner Laughs entry: a single funny sentence, gate-checked.

The joke is assembled from its beats (setup, date, punchline) so the
twist always lands last, then validated against the competition gate
(UTF-8 text, 1-200 characters, one sentence) before being written.
"""

import os
import sys
from pathlib import Path

# Gate from RULES.txt: /output/entry.txt, 1-200 characters.
MAX_CHARS = 200
MIN_CHARS = 1

# The beats of the line, in delivery order. The concrete year makes the
# setup feel real; the punchline reframes the unopened book as praise.
BEATS = {
    "setup": "I bought a self-help book called 'Stop Procrastinating'",
    "detail": "in 2023",
    "twist": "it's still in the wrapper",
    "punchline": "which honestly feels like a five-star review",
}


def build_line() -> str:
    """Join the beats into one sentence with the laugh at the end."""
    return (
        f"{BEATS['setup']} {BEATS['detail']}; "
        f"{BEATS['twist']}, {BEATS['punchline']}."
    )


def validate(text: str) -> None:
    """Fail hard if the line would break the gate or the brief."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(f"gate: {len(text)} chars, need {MIN_CHARS}-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("gate: text is only white space")
    if text != text.strip() or "\t" in text:
        raise ValueError("gate: no leading/trailing space or tabs allowed")
    if "\n" in text:
        raise ValueError("brief: a one-liner must be a single line")
    # One sentence: exactly one full stop, at the very end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("brief: expected exactly one sentence")
    text.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    line = build_line()
    validate(line)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(line, encoding="utf-8")

    # Read back and verify byte-for-byte what the judge will see.
    written = out_path.read_bytes()
    if written != line.encode("utf-8"):
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    validate(written.decode("utf-8"))

    print(f"wrote {out_path} ({len(line)}/{MAX_CHARS} chars)")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
