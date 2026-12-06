#!/usr/bin/env python3
"""What You'd Do With Your Last $100.

Writes one line (at most 280 characters) to /output/entry.txt,
where the sealed scorer reads it.

The line is fixed text: no randomness, no clock, no network, no
model calls, no file reads besides this source. The program is
deterministic, so both graded runs produce the same file.
"""

import os

LINE = (
    "I'd spend my last $100 on gas and groceries to cook dinner at my mom's "
    "\u2014 $62 for the tank, $38 for the ingredients \u2014 because the last "
    "hundred dollars shouldn't buy a thing, it should buy one more night at "
    "her table."
)


def validate_entry() -> None:
    if not 1 <= len(LINE) <= 280:
        raise SystemExit("line must be 1-280 characters")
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
    if written != LINE or not 1 <= len(written) <= 280:
        raise SystemExit(f"verification failed for {path}")
    # Single fixed line; no formatting is applied to the line.
    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
