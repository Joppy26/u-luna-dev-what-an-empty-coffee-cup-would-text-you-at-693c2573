#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM - make.fun bounty.

Slug: u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573

Deterministic, standard library only. Writes one witty text (max 160
characters) from an empty desk mug at 3 PM begging for a refill to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

No randomness, no wall clock, no network: two runs write identical bytes.
"""
import os

ENTRY = (
    "3pm. ur mug here. dry since 11, ghosted thru 2 meetings. "
    "i'm just a ring stain w/ a handle now. refill me or i hold "
    "pens for ur coworker."
)


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(outdir, "entry.txt")
    os.makedirs(outdir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
