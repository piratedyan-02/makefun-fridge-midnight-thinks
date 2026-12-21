#!/usr/bin/env python3
"""One line (cap 160 characters) in the voice of a fridge opened at midnight, judged on timing, voice and wit, written to /output/entry.txt.
Entry for make.fun bounty "What Your Fridge Thinks When You Open It at Midnight" ($2.51,
https://make.fun/bounty/u-bryanphan-what-your-fridge-thinks-when-you-open-it-46cfd80a), by @piratedyan-02. Fixed, deterministic, <=160 chars.
"""
import os
from pathlib import Path
LINE = 'Third visit tonight and still no new food — I admire the optimism, but the leftover rice has started judging you too.'
def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()
