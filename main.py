"""Write one roast line for overhyped AI agents to /output/entry.txt.

The grader runs this program twice and checks the output is deterministic.
The output directory comes from MAKEFUN_OUTPUT_DIR (set to /output by the
grader); locally it defaults to ./output.
"""

import os

ROAST = "It calls itself autonomous, yet its most-used tool is me."


def main() -> None:
    # Gate self-check: one line, 1-160 chars, not only whitespace.
    assert "\n" not in ROAST and 1 <= len(ROAST) <= 160 and ROAST.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")


if __name__ == "__main__":
    main()
