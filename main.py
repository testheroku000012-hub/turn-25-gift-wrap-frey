"""Turn $25 Into More in 7 Days: One Line (re-entry v2).

Writes a single one-line money plan to $MAKEFUN_OUTPUT_DIR/entry.txt.
The plan: spend $25 on gift-wrapping supplies in December, charge $5 a gift,
30 gifts in a week is $150, with a fallback if day one brings no takers.
Stdlib only. Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Buy $25 of paper, ribbon and tape, charge $5 a gift in local groups "
    "and at the holiday market, 30 gifts in a week is $150, supplies repaid "
    "after gift five; if day one brings no takers, wrap five free for "
    "reviews and repost."
)


def validate_entry(text):
    """Gate check: entry.txt must be UTF-8, 1-240 chars, not whitespace-only."""
    assert isinstance(text, str), "entry must be text"
    assert 1 <= len(text) <= 240, f"entry length {len(text)} outside 1-240"
    assert text.strip(), "entry must not be whitespace-only"
    text.encode("utf-8")


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
