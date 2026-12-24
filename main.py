#!/usr/bin/env python3
"""One-line cheeseburger recipe.

The whole build in a single line: soft toasted bun, seared salted
patty, melted American cheese, pickles, diced onion, ketchup and
mustard, then a one-minute wrap so the bun steams soft around it.
That wrap is the fast-food trick that turns separate parts into
one warm, melded bite.
"""

import os
import sys

ENTRY = (
    "Toast a soft bun; sear a salted beef patty, melt American cheese "
    "over it, add pickles, diced onion, ketchup and mustard, then wrap "
    "1 minute to steam."
)
MAX_CHARS = 160
REQUIRED = ("bun", "patty", "american cheese", "pickles", "onion",
            "ketchup", "mustard", "steam")


def audit(text):
    """Return (name, ok) checks the entry must pass."""
    lowered = text.lower()
    checks = [
        ("one line", "\n" not in text and "\r" not in text),
        (f"length <= {MAX_CHARS}", len(text) <= MAX_CHARS),
        ("ends with a period", text.endswith(".")),
        ("no double spaces", "  " not in text),
        ("no leading/trailing space", text == text.strip()),
    ]
    checks += [(f"has {word}", word in lowered) for word in REQUIRED]
    return checks


def selftest():
    checks = audit(ENTRY)
    for name, ok in checks:
        print(f"{'ok' if ok else 'FAIL'} {name}")
    print(f"chars={len(ENTRY)}")
    failed = [name for name, ok in checks if not ok]
    print("selftest failed: " + ", ".join(failed) if failed
          else "selftest passed")
    return 1 if failed else 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    if any(not ok for _, ok in audit(ENTRY)):
        print("entry failed audit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
