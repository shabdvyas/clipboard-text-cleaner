# Clipboard Text Cleaner

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Automation](https://img.shields.io/badge/Type-Automation-orange)

Tidy up messy pasted text — remove extra blank lines, trailing spaces, tabs, and double spaces.

## Features

- Reads from a file or standard input (pipe text straight in)
- Collapses runs of blank lines to a single blank line
- Strips trailing whitespace and normalises tabs to spaces
- Optional `--no-fix-spacing` to keep double spaces
- Writes to a file or prints cleaned text to stdout

## How to Run

```bash
echo "hello   world" | python3 clipboard_text_cleaner.py
python3 clipboard_text_cleaner.py --file messy.txt --output clean.txt
```

## Example output

```
Input:  "hello   world\n\n\n\nbye   "
Output: "hello world\n\nbye"
```

## Author

Shabd Vyas
