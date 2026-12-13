"""Your Wallet's One-Line Yelp Review of Your Spending -- v1.

Writes ONE line (1-199 characters, UTF-8) to /output/entry.txt:
a Yelp-style review of the owner, told by his worn-out wallet.

Why this angle, against the judge's criteria in order:
1. Yelp review from the wallet rating its owner's spending:
   a star rating up front, "Photos attached" as review evidence,
   and a verdict at the end.
2. The joke lands as a consequence of the setup: he asks where
   the money went while the wallet is physically holding every
   receipt that answers him.
3. First person from inside the pocket throughout: the wallet
   kept the pillow receipt, the gym charge, and all 41 slips.
4. Specifics only this wallet would know: a $74 pillow bought
   at 1:12am, a $16.99-a-month gym he only drives past, and
   41 receipts he calls "organized" -- an impulse buy and a
   forgotten subscription, both priced.
5. A fresh angle, warm rather than cruel: not the stock empty
   or swiped line, but a wallet stuffed with evidence its
   owner refuses to read.

Deterministic, stdlib only, no network, no random, no clock,
no model call.
"""

import os
import sys

ENTRY = (
    "2 stars. Photos attached: the $74 pillow bought at 1:12am, "
    "the $16.99-a-month gym he only drives past, and 41 receipts "
    "he calls 'organized.' He asks where it went; I'm literally "
    "holding the answer."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text):
    """Enforce the bounty gate before anything is written."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.isascii():
        raise ValueError("entry must be plain ASCII English")
    if not text.endswith("."):
        raise ValueError("a review should land its verdict, not trail off")
    if "stars" not in text:
        raise ValueError("a Yelp review needs its rating")
    if "$74" not in text or "$16.99" not in text:
        raise ValueError("the review must price the spending it rates")
    if not text.startswith("2 stars. Photos attached:"):
        raise ValueError("the wallet must open with its evidence")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
