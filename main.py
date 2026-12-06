#!/usr/bin/env python3
"""Drop It Like It's Prod - make.fun entry (program/v1, stdlib only).

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises the production database is gone.
"""

import os

LINE = (
    "DROP DATABASE prod; completed in 0.04 seconds. "
    "The backup I verified this morning finished 11 minutes ago, "
    "and my rollback plan is a README titled 'DO NOT RUN IN PROD' "
    "that I have never actually opened."
)


def main():
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry must be 1-280 chars, got {len(text)}")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
