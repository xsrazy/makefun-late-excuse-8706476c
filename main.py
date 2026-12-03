"""make.fun one-liner entry: Funniest Late Excuse.

Writes a single original sentence, the funniest excuse for being late,
to $MAKEFUN_OUTPUT_DIR/entry.txt as bytes, with no trailing newline.
"""

import os

LINE = "Sorry I'm late, I was briefly elected mayor of a traffic jam and had to resign before I could leave."

assert 1 <= len(LINE) <= 199, "line must be 1-199 characters"
assert LINE.strip(), "line must not be blank"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
