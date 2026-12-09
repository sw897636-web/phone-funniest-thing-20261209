#!/usr/bin/env python3
"""Entry for make.fun: The Funniest Thing Your Phone Would Say.

Writes one line, in the phone's own voice, to the make.fun output
directory. The line is fixed and the program is deterministic: every
run writes exactly the same bytes.
"""

import os

LINE = "Your alarm is set for 6 AM. I'll pretend I didn't hear it either."


def main() -> None:
    # The gate is strict: one line, 1-200 characters, not only whitespace.
    # Fail loudly here instead of shipping an entry the scorer rejects.
    stripped = LINE.strip()
    assert "\n" not in stripped and 1 <= len(stripped) <= 200, "line fails the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(path)


if __name__ == "__main__":
    main()
