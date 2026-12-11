#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

make.fun bounty entry. Limit: 1-120 characters.
Version 1, revised: you called me slow. The accusation the
owner made for years is answered at two percent battery: the
machine was carrying a whole life the whole time, and it
wants credit. The line is unchanged in this revision; the
program now exits through the interpreter's normal path with
the output flushed and closed before the chmod, so the file
the grader reads is always complete.
"""

LINE = "You called me slow. I was carrying your whole life at 2% battery. You're welcome."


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
        f.flush()
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
