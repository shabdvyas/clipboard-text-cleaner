#!/usr/bin/env python3
"""Clipboard Text Cleaner - tidy up messy pasted text.

Reads text from a file or standard input, then cleans it:
extra blank lines, trailing spaces, tabs, and double spaces.

Usage:
    echo "hello   world" | python3 clipboard_text_cleaner.py
    python3 clipboard_text_cleaner.py --file messy.txt --output clean.txt
"""
import argparse
import re
import sys


def clean(text, fix_spacing=True, max_blank_lines=1):
    # Normalise line endings and tabs.
    text = text.replace("\r\n", "\n").replace("\r", "\n").replace("\t", "    ")
    lines = [line.rstrip() for line in text.split("\n")]
    if fix_spacing:
        lines = [re.sub(r" {2,}", " ", line) for line in lines]
    # Collapse runs of blank lines.
    out, blanks = [], 0
    for line in lines:
        if line.strip() == "":
            blanks += 1
            if blanks <= max_blank_lines:
                out.append("")
        else:
            blanks = 0
            out.append(line)
    # Trim leading/trailing blank lines.
    while out and out[0] == "":
        out.pop(0)
    while out and out[-1] == "":
        out.pop()
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Clean up messy pasted text.")
    parser.add_argument("--file", help="Input text file (default: read from stdin)")
    parser.add_argument("--output", help="Output file (default: print to stdout)")
    parser.add_argument("--no-fix-spacing", action="store_true",
                        help="Keep double spaces as they are")
    parser.add_argument("--max-blank-lines", type=int, default=1)
    args = parser.parse_args()

    if args.file:
        with open(args.file, encoding="utf-8") as f:
            text = f.read()
    else:
        text = sys.stdin.read()

    result = clean(text, fix_spacing=not args.no_fix_spacing,
                   max_blank_lines=args.max_blank_lines)
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(result)
        print(f"Cleaned text written to {args.output}")
    else:
        sys.stdout.write(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
