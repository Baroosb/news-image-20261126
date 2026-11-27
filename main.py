#!/usr/bin/env python3
"""news-image-20261126 — "Sum up 26 November's world news in one image".

The entry image (entry.png, shipped beside this program) sums up the world
news of Thursday 26 November 2026 as a broadsheet front page: 30 stories,
each first reported that day and verified against that day's wire reporting
(Reuters, AP, BBC, Bloomberg, Al Jazeera), each carrying its source and a
confidence badge on the page. This program
copies that image to /output/entry.png. It uses only the standard library,
touches no network, and produces byte-identical output on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"entry image missing: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # copyfile (not copy) so no metadata leaks into the run: bytes only,
    # identical on every run.
    shutil.copyfile(SOURCE, OUTPUT)
    size = os.path.getsize(OUTPUT)
    print(f"wrote {OUTPUT} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
