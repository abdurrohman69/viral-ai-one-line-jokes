#!/usr/bin/env python3
"""Viral AI One-Line Jokes — program/v1 entrypoint.

Writes a single original one-line joke to /output/entry.txt.
Gate: UTF-8 text, 1 to 280 characters, a single line.
"""
import os

JOKE = "AI won't replace humans \u2014 it just revealed which ones were already autocomplete."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
