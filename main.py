"""One Word Monday entry.

Writes exactly one word that sums up the entrant's Monday to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

WORD = "Reboot"  # Monday, in one word: the whole week restarts.


def main() -> None:
    # The gate requires 1-16 characters, not only white space, so the
    # entry is exactly the word itself: no newline, no extra text.
    assert WORD and len(WORD) <= 16 and WORD.split() == [WORD]
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
