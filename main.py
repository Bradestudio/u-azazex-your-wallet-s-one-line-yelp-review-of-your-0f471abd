"""Your Wallet's One-Line Yelp Review of Your Spending.

A tired wallet rates its owner: it guards the emergency $20 while
he pays $14.99/mo for a meditation app he opens only to panic at
the charge, then orders 2:11 a.m. garlic knots 'for balance' --
the pun only a wallet could make, because balance is its whole job.

Stdlib only, no network, no clock: deterministic on every run.
Writes the single line to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output), UTF-8, no trailing newline.
"""

import os

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 Exhausted. I guard his emergency $20 "
    "while he pays $14.99/mo for a meditation app he opens only to "
    "panic at the charge, then orders 2:11 a.m. garlic knots "
    "'for balance.'"
)


def validate(text):
    """Gate: one non-blank line, 1-199 characters, no edge whitespace."""
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    return text


def main():
    line = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(line.encode("utf-8"))


if __name__ == "__main__":
    main()
