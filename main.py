#!/usr/bin/env python3
"""Write a reusable cold-email subject-line formula with one example.

Angle: a peer's receipt. Name the recipient, cite a comparable company's
measured gain and timeframe, credit one small change, then offer a short
teardown instead of a meeting. Every slot forces a concrete detail, so the
line cannot be sent with vague praise.
"""

import os
from pathlib import Path

ENTRY = (
    "Formula: [First name], [peer company] [gained metric] in [timeframe] "
    "by [one small change] — want the [2-minute teardown]?\n"
    "Example: Priya, Northwind lifted demo bookings 31% in 14 days "
    "by deleting one signup field — want the 2-minute teardown?\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
