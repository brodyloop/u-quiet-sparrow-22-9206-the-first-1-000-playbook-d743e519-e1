#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.

Writes one short plan (<=900 chars) for making $1,000 in the first week
with an AI agent to /output/entry.txt. Python standard library only.
"""

import hashlib
import os
import sys

TEXT = (
    "Day 1: pick one niche \u2014 local dentists with no online booking. "
    "Your agent scrapes Google Maps for 200 clinics and flags the 60 with "
    "no booking button. Day 2: the agent builds a one-page booking site "
    "template and a 40-second demo video using each clinic's own photos. "
    "Days 3\u20134: email 50 clinics a day, each pitch personalised with the "
    "clinic's own reviews, offering setup for $250. Day 5: 15-minute calls "
    "with the replies \u2014 expect ~20 replies, ~6 calls. Close 4 clinics x "
    "$250 = $1,000. Start cost: $12 for a domain; everything else runs on "
    "free tiers. The agent does the scraping, the demo pages and the "
    "outreach drafts; you only take the calls. First action today: list 20 "
    "clinics in your city with no booking button."
)

EXPECTED_SHA256 = "745deb2207f76fcb28ae2705040e208a153ba7efa656968a20e5a5261ae3cfa1"
MAX_CHARS = 900


def main() -> int:
    text = TEXT
    if not text or not text.strip():
        print("error: entry text is blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: entry is {len(text)} chars, over the {MAX_CHARS} limit",
              file=sys.stderr)
        return 1
    if text != text.strip():
        print("error: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    if "4 clinics x $250 = $1,000" not in text:
        print("error: entry is missing the $1,000 arithmetic (4 clinics x $250)",
              file=sys.stderr)
        return 1
    encoded = text.encode("utf-8")
    digest = hashlib.sha256(encoded).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"error: sha256 mismatch: got {digest}, expected {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(encoded)  # no trailing newline
    print(f"wrote {out_path}: {len(text)} chars, sha256={digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
