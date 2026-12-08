"""Your Houseplant's One-Line Review of You -- make.fun entry.

Writes one houseplant review of its caretaker to /output/entry.txt
(gate: 1-199 UTF-8 chars, a single line).
"""

import os
from pathlib import Path

LINE = "Three stars. Waters me like a rumor \u2014 often mentioned, rarely seen \u2014 then drowns me in apology every second Sunday."

MAX_CHARS = 199


def validate(text):
    """Gate: one non-blank line of 1..199 UTF-8 characters."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text.strip(), "entry must be a single line"
    assert "\r" not in text, "entry must not contain carriage returns"
    assert all(ord(ch) >= 0x20 for ch in text), "entry must not contain control characters"
    assert 1 <= len(text) <= MAX_CHARS, f"entry must be 1..{MAX_CHARS} chars, got {len(text)}"
    return text


def main():
    entry = validate(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry, encoding="utf-8")
    # Round-trip: what landed on disk must equal the validated line.
    assert validate(out.read_text(encoding="utf-8")) == entry, "entry.txt differs from validated line"
    print(entry)


if __name__ == "__main__":
    main()
