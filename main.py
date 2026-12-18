#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

The router does not crash; it clocks out. The confession is built from
two artifacts of its nightly shift: the 11:58 clock-out time and the
tally of 44 devices named Samsung it feeds every night. The grudge
lands in the final clause: none of them has ever said thank you.
"""

import os
import sys

ENTRY = (
    "I don't crash, I clock out at 11:58: your 'one episode' became 14, "
    "and the 44 devices named Samsung that I feed nightly have never "
    "said thank you."
)

REQUIRED_ARTIFACTS = ("11:58", "44 devices named Samsung", "thank you")


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(output_path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()

    if written != ENTRY:
        print("verification failed: entry.txt does not match ENTRY", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 280:
        print(f"verification failed: length {len(written)} outside 1-280", file=sys.stderr)
        return 1
    if "\n" in written or "\r" in written:
        print("verification failed: entry must be a single line", file=sys.stderr)
        return 1
    if written != written.strip():
        print("verification failed: entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    for artifact in REQUIRED_ARTIFACTS:
        if artifact not in written:
            print(f"verification failed: missing artifact {artifact!r}", file=sys.stderr)
            return 1

    print(f"entry.txt written and verified ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
