#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Writes the fridge light's one-line testimony to /output/entry.txt.
The gate wants exactly one UTF-8 line of 1-160 characters.
"""

import os

# The line, as witnessed by the fridge light: a concrete leftover
# (the sister's birthday cake, her name still in the icing), the
# muttered mid-bite excuse ("evening out" the slices), who takes the
# blame at breakfast (Mom), and the twist that reframes the blame:
# Mom has been evening it out too. "Again" is the light's long night
# talking — this is not the first raid it has lit.
# (First draft ran 168 chars, over the 160 gate; this one is tighter
# and the image is sharper.)
LINE = (
    "You're 'evening out' your sister's birthday cake again, eating "
    "through her name in icing; Mom gets blamed at breakfast, "
    "though she's been evening it too."
)

assert 1 <= len(LINE) <= 160, f"entry line is {len(LINE)} chars, gate is 1-160"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Fallback for environments where /output is not writable:
        # still leave the entry next to the program.
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
