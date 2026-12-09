#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun bounty entry.

Writes one short, concrete 7-day plan for making $1,000 in the first
week with an AI agent to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The plan is fixed text: deterministic, byte-identical on every run.
"""

import os

PLAN = (
    "Sell one thing: an AI text-back agent for realtors. "
    "Day 1: the agent scans Zillow in your city for 60 realtors whose "
    "listings show a mobile but no instant reply, and drafts each a "
    "personal email naming one of their listings. "
    "Day 2: send all 60: 'I built a demo that answers your missed "
    "enquiries in 60 seconds \u2014 want it on your number?' "
    "Day 3-4: 10-minute live demos \u2014 the agent takes a test call, "
    "texts the caller back, books a viewing. "
    "Close 4 at $250 setup, paid by card via a Stripe payment link "
    "before you build anything. "
    "Day 5-7: the agent installs each one (Twilio number, reply "
    "scripts, viewing calendar), 90 minutes each. "
    "Math: 60 emails, ~12 replies, 6 demos, 4 sales = $1,000. "
    "Start-up cost $0: free trials, Stripe link free, the $1 Twilio "
    "number comes out of the client's $250. "
    "Allow 2 no-shows and 1 refund; 3 sales still banks $750."
)


def main() -> None:
    # Gate: the bounty scores /output/entry.txt only when it is 1-900
    # characters of UTF-8 text. Fail loudly instead of writing an
    # invalid entry.
    assert 1 <= len(PLAN) <= 900, f"plan is {len(PLAN)} chars, gate is 900"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PLAN)
    print(f"wrote {path}: {len(PLAN)} chars")


if __name__ == "__main__":
    main()
