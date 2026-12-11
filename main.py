#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

make.fun bounty entry. Limit: 1-120 characters.
Version 3: survived everything except this. The machine lists
the disasters it lived through, then dies mid-sentence at one
percent: the service record makes the small ending land.
"""

LINE = "I survived 4,000 tabs and one spilled coffee, and this is how I go: at 1%, mid-sentence."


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
