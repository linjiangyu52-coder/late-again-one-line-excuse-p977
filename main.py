"""Late Again: The One-Line Excuse Contest entry.

Writes one funny excuse for being late to /output/entry.txt.
The contest gate accepts UTF-8 text of 1 to 160 characters on a
single line, so the program checks its own line before writing
and refuses to emit anything that would fail that gate.
"""

import os
import sys

# The excuse: early, pleased with myself, and confidently in the
# wrong building. The repeated "smug" is the joke's hinge — the
# pride arrives on time even though I do not.
LINE = (
    "Sorry I'm late — I left early enough to be smug, "
    "then spent nine minutes being smug in the wrong building's lobby."
)

MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line if it passes the contest gate, else exit."""
    if not line.strip():
        sys.exit("entry line is empty")
    if "\n" in line or "\r" in line:
        sys.exit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry line is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def output_path() -> str:
    """Prefer the grader's /output directory; fall back to cwd."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main() -> None:
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}: {line}")


if __name__ == "__main__":
    main()
