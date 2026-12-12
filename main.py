"""Write the honest restart-required popup one-liner to /output/entry.txt.

The bounty caps the line at 199 characters; LINE below is the entry text
and must stay byte-for-byte identical, so edits here should only touch
the surrounding plumbing, never the wording.
"""

import os
import sys

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Restart required to install updates: we waited until your 40 unsaved tabs, "
    "unsaved draft, and one fragile train of thought aligned — then chose violence. "
    "[Restart now] [Remind me in 4 minutes]"
)


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Write LINE to *path*, creating the parent directory if needed."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


def check() -> int:
    """Self-test: the line must fit the cap, stay one line, keep its buttons."""
    problems = []
    if len(LINE) > MAX_CHARS:
        problems.append(f"line is {len(LINE)} chars, over the {MAX_CHARS} cap")
    if "\n" in LINE:
        problems.append("line contains a newline; it must be a single line")
    for button in ("[Restart now]", "[Remind me in 4 minutes]"):
        if button not in LINE:
            problems.append(f"missing button {button}")
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}", file=sys.stderr)
        return 1
    print(f"OK: {len(LINE)}/{MAX_CHARS} chars, single line, both buttons present")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args == ["--check"]:
        return check()
    if args == ["--print"]:
        print(LINE)
        return 0
    if args:
        print("usage: python3 main.py [--check | --print]", file=sys.stderr)
        return 2
    write_entry()
    return 0


if __name__ == "__main__":
    sys.exit(main())
