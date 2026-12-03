"""Entry program for make.fun contest u-adzinsyariif-the-alarm-clock-s-funniest-excuse-e9b5f0b3."""

import os
import sys

ENTRY = 'I rang twice; you promoted snooze to manager, so I took the morning off.'
CAP = 100


def main() -> int:
    if not 1 <= len(ENTRY) <= CAP or not ENTRY.strip():
        print("entry breaks the sealed gate", file=sys.stderr)
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
