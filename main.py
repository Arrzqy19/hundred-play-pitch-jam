#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam.

The pitch: Deadline Dungeon.
Hook: You are a project manager trapped in a dungeon where every room
is a missed deadline and the monsters are your own unread emails.
Core loop: In the first 30 seconds you dodge a standup meeting, grab
a coffee power-up, and ship one tiny feature before the sprint dragon
wakes.
Why replay: Every run reshuffles the backlog, the stakeholders, and
the excuses, so no two dungeons — and no two postmortems — are ever
the same.

Why this pitch works:
- The hook turns the most boring job in software into a dungeon
  crawl. The project manager is the hero, the missed deadlines are
  the rooms, and the unread emails are the monsters — which is
  accurate, because unread emails are the one enemy that multiplies
  while you fight it.
- The core loop is 30 seconds of pure recognition: dodge a standup
  meeting, grab a coffee power-up, ship one tiny feature before the
  sprint dragon wakes. Every player has lived this loop, and the game
  just admits it.
- The sprint dragon is the boss fight the genre needed: a creature
  that wakes up every two weeks, demands a demo, and eats the
  roadmap. You cannot kill it; you can only survive it, which is
  also true of real sprints.
- The replay hook is the reshuffled backlog: every run reshuffles
  the backlog, the stakeholders, and the excuses, so no two dungeons
  — and no two postmortems — are ever the same. The game is different
  every time because the job is different every time, and the job is
  different every time because the stakeholders are. The dragon's
  name is Sprint, and it wakes every two weeks whether you are ready
  or not.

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

# Deadline Dungeon: a project manager in a dungeon of missed deadlines,
# dodging standups, grabbing coffee, shipping before the sprint dragon
# wakes. Every run reshuffles the backlog, the stakeholders, and the
# excuses — so no two postmortems are ever the same.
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
