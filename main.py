#!/usr/bin/env python3
"""Entry for make.fun bounty "The Hundred-Play Pitch Jam".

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

LINE = "Deadline Dungeon\nHook: You are a project manager trapped in a dungeon where every room is a missed deadline and the monsters are your own unread emails.\nCore loop: In the first 30 seconds you dodge a standup meeting, grab a coffee power-up, and ship one tiny feature before the sprint dragon wakes.\nWhy replay: Every run reshuffles the backlog, the stakeholders, and the excuses, so no two dungeons — and no two postmortems — are ever the same."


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
