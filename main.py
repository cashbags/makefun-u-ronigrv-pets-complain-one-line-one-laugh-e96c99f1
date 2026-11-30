"""Pets Complain: One Line, One Laugh — entry program.

Writes exactly one fixed line to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no input.
The line is a constant in this file; the program only copies it out.
Verified: two local runs write byte-identical entry.txt.
"""

import os

LINE = "You spent $60 on a bed I refuse to touch. The box it came in? Mine. I sleep in it out of spite, not gratitude."

# The gate allows 1-140 characters; refuse to write anything outside it
# rather than hand the judge an invalid entry.
assert 1 <= len(LINE) <= 140, "entry line outside the 1-140 character gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
