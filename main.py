#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

make.fun bounty entry. Limit: 1-120 characters.
Version 2, revised: the final log. A dying machine files its
last system report and the only line in it is the owner's
denial, quoted back at the moment the screen gives up. The
line is unchanged in this revision; the guard below now also
rejects stray surrounding whitespace so the judged text is
byte-identical to the line above.
"""

LINE = 'Final log: fan loud, screen dim, owner still saying "just one more minute."'


def main() -> None:
    # Gate: one line, 1-120 characters, the laptop's last words.
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} exceeds limit 120"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not carry stray whitespace"
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
