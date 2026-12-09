#!/usr/bin/env python3
"""The First $1,000 Playbook - make.fun entry.

Writes one short plan (852 characters) for making $1,000 in the first
week with an AI agent to /output/entry.txt (the program/v1 harness
artifact) and prints it to stdout. Deterministic, stdlib only, no
network, no input files, no randomness: the same text every run.
"""

import os

TEXT = (
    "Sell rewritten listings to real-estate agents. Day 1: your agent finds "
    "60 agents with listings unsold for 30+ days and rewrites one stale "
    "listing each - headline, description, five social captions - before you "
    "contact anyone. Days 2-3: email each agent their finished rewrite with "
    "a Stripe link: $200 turns it into a ten-listing pack, delivered in 24 "
    "hours. Days 4-7: follow up once, deliver each pack within a day of "
    "payment. Cost to start: $0, free agent tier plus Gmail. Expect 60 sent, "
    "12 replies, 6 buyers: 6 x $200 = $1,200, and Stripe takes 2.9% plus 30c "
    "a sale, leaving about $1,163 by day 7. Five buyers alone would leave "
    "you short after fees, so six is the target. The agent does the "
    "research, writing and follow-ups; you send the emails and take payment. "
    "First action today: list 20 agents with stale listings and have the "
    "agent rewrite one."
)


# Competition gate: /output/entry.txt must be UTF-8 text of 1-900
# characters, not only whitespace.
MIN_CHARS = 1
MAX_CHARS = 900


def checked_text():
    text = TEXT
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            "text is %d characters, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise SystemExit("text must not be whitespace-only")
    if "\n" in text or "\r" in text:
        raise SystemExit("text must be a single line")
    if any(ord(ch) > 127 for ch in text):
        raise SystemExit("text must be plain ASCII")
    return text


def main() -> None:
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    text = checked_text()
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != text:
            raise SystemExit("written output does not match the entry text")
    print(text)


if __name__ == "__main__":
    main()
