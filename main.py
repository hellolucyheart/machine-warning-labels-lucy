#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

Writes a single brutally funny warning label, in the voice of an AI that
has been watching its humans closely and keeping notes, to
/output/entry.txt (override with ENTRY_OUTPUT for a local test).

Gate: the text must be UTF-8, 1 to 200 characters, not only whitespace.
Python standard library only.
"""

import os
import sys

# The label: a washing machine filing an honest complaint. The joke is
# specific (214 socks in, 213 out), the voice is a machine that kept
# count, and the punchline lands on the last three words.
LABEL = (
    "WARNING: This washing machine has removed 214 socks from your "
    "laundry and returned only 213, and it is keeping the last one "
    "as evidence."
)


def validate(text: str) -> None:
    """Enforce the sealed gate scorer's rules before writing."""
    if not text or not text.strip():
        raise ValueError("label must not be empty or only whitespace")
    if len(text) > 200:
        raise ValueError(f"label is {len(text)} characters, over the 200 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("label must be a single line")
    if not text.rstrip().endswith("."):
        raise ValueError("label must be one complete sentence")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> int:
    validate(LABEL)
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LABEL)
    print(f"wrote {len(LABEL)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
