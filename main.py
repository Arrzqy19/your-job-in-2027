#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line.

The line: "By 2027 my job will be explaining to an AI why the thing
it just did perfectly is still, somehow, wrong."

Why this line works:
- The job of the future is not doing the work; it is quality control
  for the machines that do the work. The AI does the thing, and the
  human's job is to stand next to it and say: yes, but no.
- "Did perfectly" versus "still, somehow, wrong" is the gap the line
  lives in. Perfectly means correct by every measure the AI was
  given; wrong means it fails the measure nobody wrote down — taste,
  context, judgment, the thing the client actually wanted.
- "Somehow" is the most honest word in the line. It admits the reason
  is hard to articulate, which is exactly why the job still belongs
  to a human: the wrongness is real, and it cannot be put into a
  prompt.
- Explaining to an AI is the new human skill, and it is also the
  oldest one: telling something powerful that it missed the point,
  politely, and hoping it listens this time. The AI, for its part,
  will say thank you, adjust the thing slightly, and do it perfectly
  wrong again.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# The job of 2027: explaining to an AI why the thing it did perfectly
# is still, somehow, wrong. Correct by every measure, wrong anyway.
LINE = "By 2027 my job will be explaining to an AI why the thing it just did perfectly is still, somehow, wrong."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
