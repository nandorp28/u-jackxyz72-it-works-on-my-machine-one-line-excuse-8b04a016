"""Write the one-line excuse entry to the output directory.

The grader runs this program with a read-only repository and expects a
single UTF-8 line of at most 200 characters at /output/entry.txt.
OUTPUT_DIR may override the output directory for local testing; the
program never writes beside itself.
"""

import os
import sys

MAX_CHARS = 200

LINE = (
    "It works on my machine — my browser still runs March's service "
    "worker, so at the 9:00 demo I presented last month's app while "
    "the client clicked this month's broken one."
)


def validate(line: str) -> str:
    """Return the line if it satisfies the gate, else raise ValueError."""
    cleaned = " ".join(line.split())
    if not cleaned:
        raise ValueError("entry line is empty")
    if len(cleaned) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(cleaned)} characters, over {MAX_CHARS}"
        )
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be a single line")
    return cleaned


def main() -> int:
    line = validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
