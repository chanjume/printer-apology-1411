#!/usr/bin/env python3
"""The Printer Apology: the office printer apologises for a 2:47 a.m. misprint.

Lan asked for 2 copies of her 40-page report. The printer printed 200,
then jammed on copy 199 — and panicked. A genuine apology, not a comeback:
it names a real person, a real time, a real count, and ends on the confession.
"""
import os

ENTRY = (
    "Sorry, Lan: at 2:47 a.m. I printed your 40-page report 200 times "
    "instead of 2, then jammed on copy 199. I panicked."
)
# 115 characters: setup (Lan, 2:47 a.m., 200 copies instead of 2) + punch
# (jammed on copy 199, then the confession: "I panicked.").

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
