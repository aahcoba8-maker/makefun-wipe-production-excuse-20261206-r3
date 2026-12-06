#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production (R3 entry).

Writes a single first-second developer blurt to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt): one line, UTF-8, no trailing newline.
"""

import os

LINE = "Wait\u2014 it took 0.04 seconds to delete seven years of data."


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"entry must be 1-140 chars, got {len(LINE)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = LINE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    print(f"Wrote {len(data)} bytes to {path}")


if __name__ == "__main__":
    main()
