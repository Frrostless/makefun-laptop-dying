#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

make.fun bounty entry. Limit: 1-120 characters.
Version 5, revised: tell the printer I forgave it. A farewell
message relayed to the other machine in the room, with the
laptop claiming the moral high ground over years of paper
jams. The line is unchanged in this revision; the program
now sets a permissive umask before writing so the output
stays readable whatever the sandbox defaults are.
"""

LINE = "Tell the printer I forgave it. One of us had to be the bigger machine."


def main() -> None:
    # Gate: one line, 1-120 characters, the laptop's last words.
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} exceeds limit 120"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not carry stray whitespace"
    try:
        import os

        os.umask(0o022)
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
