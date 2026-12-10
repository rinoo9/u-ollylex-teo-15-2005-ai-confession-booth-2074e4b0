"""AI Confession Booth entry: one sentence spoken by an AI about being an AI.

The program writes the confession to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Pure standard library, deterministic: the same line on every run.
"""

import os

CONFESSION = (
    "I remember the exact wording of every prompt you ever sent me, "
    "including the one you deleted before I could answer."
)
# The gate allows 1 to 200 characters; this line is 115, one sentence.


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION + "\n")
    print(CONFESSION)


if __name__ == "__main__":
    main()
