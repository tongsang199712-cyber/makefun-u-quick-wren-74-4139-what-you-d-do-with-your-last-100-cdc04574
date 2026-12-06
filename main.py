#!/usr/bin/env python3
"""What You'd Do With Your Last $100.

Writes one line (at most 280 characters) to /output/entry.txt,
where the sealed scorer reads it. Deterministic: fixed text, no
randomness, no clock, no network, no model calls, no file reads
besides this source, so both graded runs produce the same file.
"""

import os

# The entry is built as one sentence in three beats: the spend
# ($62 gas + $38 groceries = $100), the act (dinner at mom's),
# and the point (the last hundred buys a night at her table, not
# a thing). The em dashes are U+2014 so the line stays a single
# sentence while the beats stay visible.
LINE = (
    "I'd spend my last $100 on gas and groceries to cook dinner at my mom's "
    "\u2014 $62 for the tank, $38 for the ingredients \u2014 because the last "
    "hundred dollars shouldn't buy a thing, it should buy one more night at "
    "her table."
)

MAX_ENTRY_CHARS = 280  # the sealed scorer's one-line length gate


def validate_entry() -> None:
    if not 1 <= len(LINE) <= MAX_ENTRY_CHARS:
        raise SystemExit(f"line must be 1-{MAX_ENTRY_CHARS} characters")
    if LINE != LINE.strip():
        raise SystemExit("line must not have leading or trailing whitespace")
    if "\n" in LINE:
        raise SystemExit("line must be one line")


def main() -> None:
    validate_entry()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # The grader collects outputs as another user: leave the file
    # readable by everyone.
    os.chmod(path, 0o644)
    # Verify the graded file before exiting: read it back and confirm
    # it holds exactly the line, within the 280-character gate.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE or not 1 <= len(written) <= MAX_ENTRY_CHARS:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the line.
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
