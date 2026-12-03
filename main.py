"""Entry program for make.fun's Alarm Clock's Funniest Excuse bounty.

Writes one excuse spoken by an alarm clock to /output/entry.txt.
The sealed gate requires UTF-8 text of 1 to 100 characters.
"""

import os
import sys

SETUP = "I rang twice"
# The twist: snooze gets promoted, so the clock clocks out.
TWIST = "you promoted snooze to manager, so I took the morning off."
EXCUSE = f"{SETUP}; {TWIST}"
CAP = 100


def validate(text: str) -> str | None:
    if not 1 <= len(text) <= CAP:
        return f"excuse length {len(text)} outside 1..{CAP}"
    if "\n" in text or not text.strip():
        return "excuse must be one non-empty line"
    return None


def main() -> int:
    problem = validate(EXCUSE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
