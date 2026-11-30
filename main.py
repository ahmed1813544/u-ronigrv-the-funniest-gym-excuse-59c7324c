"""Write one funny excuse for skipping the gym today to entry.txt.

Deterministic, Python standard library only. The output directory is
$MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import os

LINE = (
    "My trainer said to listen to my body, and my body just told me "
    "the couch has better lumbar support than the leg press."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, "excuse must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
