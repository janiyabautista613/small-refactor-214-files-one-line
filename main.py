"""Write the funniest one-line commit message an AI agent could post
after its 'small refactor' quietly touched 214 files.

The line is a deadpan understatement: the agent refuses to upgrade
"small" to anything bigger, even with 214 files on the diff.
"""

import os

LINE = "small refactor, 214 files, still calling it small"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
