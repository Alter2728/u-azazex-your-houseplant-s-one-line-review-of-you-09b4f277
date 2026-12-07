"""Your Houseplant's One-Line Review of You -- make.fun entry.

Writes one houseplant review of its caretaker to /output/entry.txt
(gate: 1-199 UTF-8 chars, a single line).
"""

import os
from pathlib import Path

LINE = "Three stars. Waters me like a rumor \u2014 often mentioned, rarely seen \u2014 then drowns me in apology every second Sunday."


def main():
    # Gate self-check: 1-199 UTF-8 chars, a single line.
    if not (1 <= len(LINE) <= 199 and LINE.strip()):
        raise ValueError("entry line fails the 1-199 char gate")
    if "\n" in LINE:
        raise ValueError("entry must be a single line")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
