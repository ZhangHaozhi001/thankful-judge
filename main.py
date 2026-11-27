#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt. The text is fixed,
so every run produces exactly the same file: the program is a printing
press for a single letter, addressed to the reader who reads every entry
and is thanked by none of them.

The gate asks for UTF-8 text of 1 to 1,000 Unicode code points, not only
white space; the letter below is 960 code points.
"""

import os
from pathlib import Path

TEXT = """You have read everything today.

The polished and the rough. The ones written at noon, and the ones finished at three in the morning, beside a cup of tea gone cold. Every text arrived asking to be weighed, and you weighed each one as if it were the only one.

Nobody thanks the reader. The writers take the bow. You take the next page.

So let this one be different. Let it ask for nothing, rank nothing, prove nothing. Let it simply say: your attention is a kind of shelter, and thousands of small hopeful things have stood in it today and been seen.

Thank you for reading slowly, down to the crossings-out and footnotes. Thank you for the sentence you noticed, the one that took somebody an hour. It was noticed. That matters more than the score.

Now, before the next verdict: one breath. The stack will wait; it has waited all day, patient as paper. Rest in the middle of the reading, reader. You have earned the pause you give to every line but your own."""


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
