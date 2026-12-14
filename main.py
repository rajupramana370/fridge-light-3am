#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M.

Writes the fridge light's one-line testimony to /output/entry.txt.
The gate wants exactly one UTF-8 line of 1-160 characters.
"""

import os

# The line, as witnessed by the fridge light: a concrete leftover, the
# muttered excuse, who takes the blame at breakfast, and a final twist.
LINE = (
    "You're eating the last lemon bar Mom hid behind the pickles, "
    "muttering 'she makes too many anyway' — Dad's sleepwalking "
    "takes the blame at breakfast, and he'll confess."
)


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
