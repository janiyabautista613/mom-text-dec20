# SPDX-License-Identifier: MIT
"""Mom Just Learned to Text: The One-Liner — make.fun entry.

Writes the one-line entry text to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""

import os

ENTRY = "Hi Satan, dinner Sunday at 6. *Satan. **Satan. WHY. I mean Sarah. The phone hates you. Love, Mom"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
