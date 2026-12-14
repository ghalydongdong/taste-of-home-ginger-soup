#!/usr/bin/env python3
"""Taste of home: one dish, one trick (<=200 chars)."""
import os

ENTRY = (
    "Mom's chicken soup: she toasts the ginger skin-on over the open "
    "flame until it blisters black — that smoky minute is the whole "
    "house I grew up in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
