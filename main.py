#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the entry to ``entry.txt`` in the output directory
(``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``).

The entry is one context sentence plus the line itself, quoted as speech,
written byte-exact with no trailing newline so the gate counts exactly the
text and nothing else. Total: 100 characters (102 bytes), inside the 140 cap.
"""

import os

ENTRY = (
    "The boss asked for volunteers. The room went quiet.\n"
    "\"I'll do it \u2014 wait, what am I volunteering for?\""
)


def main():
    assert 1 <= len(ENTRY) <= 140, "entry must fit the 140-character cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
