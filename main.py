"""Your Wallet the Day After Payday: One Honest Line.

Writes one honest line in the wallet's own voice: a single English
line of 1 to 200 characters.

Craft, from the visible pattern of similar finished one-line comedy
bounties (the dog's Yelp review that placed 117th of 3,523 in its
fourth round, Phone Dies at 1%, The Printer Excuse Open) plus this
bounty's judge brief: the wallet speaks in first person, the exact
amounts that emptied it are named one by one ($2,847 in, $1,150
rent, a $612 wedding envelope for a cousin met twice, $89.99 shoes
that were '40% off'), and the payoff lands last — $3.40 left, but
the owner's confidence somehow still full. Drafts ending on an
expired coupon or a loyalty card were cut: the confidence twist is
the relatable sting the brief asks for, and every shorter draft cut
either the cousin detail or the exact shoe price that makes the
cascade feel true. Revision after the first local check: the line
itself was kept word for word, since trimming the cousin detail or
the shoe price to shorten it only weakened the specificity the
judge brief rewards.
"""

import os
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Friday I held $2,847. Saturday took $1,150 rent, $612 for a "
    "cousin's wedding envelope (met him twice), and $89.99 '40% off' "
    "shoes. I now hold $3.40 and his confidence, which is somehow "
    "still full."
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "line must be 1 to 200 characters"
    assert "\n" not in LINE, "line must be one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
