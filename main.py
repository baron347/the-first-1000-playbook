#!/usr/bin/env python3
"""The First $1,000 Playbook — a one-week plan writer.

Writes one fixed, deterministic plan to /output/entry.txt: how a newcomer
makes $1,000 in the first week with an AI agent — sell a $250 AI
review-reply + FAQ setup to 4 local dental clinics, with the day-by-day
steps, the arithmetic (4 x $250 = $1,000), the $0 start cost, and the first
action to take today. The plan is the entry, so the program's job is only
to deliver it byte-for-byte, every run. Standard library only, no network.
"""

import os
import sys

ENTRY = (
    "THE $1,000 FIRST WEEK: sell one small AI service to local clinics \u2014 "
    "an AI review-reply + FAQ setup, $250 flat.\n"
    "\n"
    "Day 1: your agent finds 100 dentists in your city with unanswered "
    "Google reviews and drafts each a personal email offering the setup. "
    "Start cost: $0 \u2014 free agent tier, Gmail, Google Docs.\n"
    "\n"
    "Days 2\u20133: send all 100 emails. Expect ~10 replies, 5 calls. Close "
    "4 clinics at $250 each: 50% deposit by bank transfer before you "
    "start, 50% on delivery.\n"
    "\n"
    "Days 4\u20136: the agent drafts each clinic's reply templates and FAQ "
    "answers from its website; you paste them into Google Business "
    "Profile. 2 hours per clinic.\n"
    "\n"
    "Day 7: collect the 4 balances. Math: 4 x $250 = $1,000, no fees on "
    "bank transfer. If only 2 close, email 100 more \u2014 the list and "
    "drafts already exist.\n"
    "\n"
    "First action today: tell your agent 'Find 100 dentists in my city "
    "with unanswered Google reviews and draft one outreach email each.'"
)


def main() -> int:
    # The gate scorer only judges 1-900 characters; refuse to ship a plan
    # outside the gate instead of silently entering an invalid entry.
    if not 1 <= len(ENTRY) <= 900:
        raise SystemExit(f"entry must be 1-900 characters, got {len(ENTRY)}")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
