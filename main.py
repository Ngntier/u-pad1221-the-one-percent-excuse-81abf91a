"""The One Percent Excuse — entry program.

The laptop speaks for itself, in first person, at the exact moment its
battery gives out. The joke's turn: it was never really dying slowly —
it chose to linger at one percent to watch its owner panic.
"""

import os
import sys


def build_excuse() -> str:
    # The line is assembled from two beats: the confession (it could have
    # died earlier) and the payoff (it stayed to enjoy the show).
    confession = "I could have died hours ago, "
    payoff = "but I stayed at one percent to watch how fast you type when you're scared."
    return confession + payoff


def main() -> int:
    line = build_excuse()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
