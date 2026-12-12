"""Entry for the instant-noodle Yelp review contest.

The packet does the talking: one line, stars included,
written to entry.txt under the output directory.
"""

import os
import sys

CAP = 199

# Two stars, and both of them are for showing up on time.
REVIEW = (
    "★★☆☆☆ Boiled at 2:11 a.m. beside a gym bag packed for a 6 a.m. run "
    "and slides due at nine. I'm not dinner; I'm the only deadline he met."
)


def main() -> int:
    if not 1 <= len(REVIEW) <= CAP:
        print(f"review is {len(REVIEW)} chars, cap is {CAP}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")
    print(f"wrote {len(REVIEW)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
