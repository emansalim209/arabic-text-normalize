"""Tidy Arabic text before pasting it into reports, sheets or messages.

Standard library only. Usage:

    python3 normalize.py input.txt > clean.txt
    echo "العَرَبِيَّة" | python3 normalize.py

What it does:
  * removes tashkeel (harakat) and tatweel
  * unifies alef forms (أ إ آ -> ا)
  * unifies ya (ى -> ي) and ta marbuta (ة -> ه) - the second one is
    optional because it is not correct for every word
  * collapses repeated whitespace and trims lines
"""

import argparse
import re
import sys

TASHKEEL = re.compile(r"[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED]")
TATWEEL = "\u0640"


def strip_tashkeel(text):
    return TASHKEEL.sub("", text.replace(TATWEEL, ""))


def unify_alef(text):
    return re.sub(r"[\u0622\u0623\u0625]", "\u0627", text)


def unify_ya(text):
    return text.replace("\u0649", "\u064A")


def unify_ta_marbuta(text):
    return text.replace("\u0629", "\u0647")


def tidy(text, ta_marbuta=False):
    text = strip_tashkeel(text)
    text = unify_alef(text)
    text = unify_ya(text)
    if ta_marbuta:
        text = unify_ta_marbuta(text)
    lines = [re.sub(r"[ \t]+", " ", line).strip() for line in text.splitlines()]
    return "\n".join(line for line in lines if line)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Normalize Arabic text.")
    parser.add_argument("path", nargs="?", help="file to read (default: stdin)")
    parser.add_argument("--ta-marbuta", action="store_true",
                        help="also turn ة into ه")
    args = parser.parse_args(argv)

    if args.path:
        with open(args.path, encoding="utf-8") as handle:
            raw = handle.read()
    else:
        raw = sys.stdin.read()

    sys.stdout.write(tidy(raw, ta_marbuta=args.ta_marbuta) + "\n")


if __name__ == "__main__":
    main()
