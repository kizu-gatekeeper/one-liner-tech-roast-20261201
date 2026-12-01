"""A one-line roast of tech and AI.

Writes the roast to entry.txt in the output directory (MAKEFUN_OUTPUT_DIR,
default /output) for make.fun's One-Line Tech Roast.
"""

import os
import sys

LINE = "AI promised to replace us all, yet here I am at 2 a.m. explaining to a chatbot that no, I did not mean to order 400 rubber ducks."
MAX_CHARS = 160


def main():
    if len(LINE) > MAX_CHARS:
        sys.exit(f"line is {len(LINE)} chars, over the {MAX_CHARS} cap")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    if not written.strip() or len(written.strip()) > MAX_CHARS:
        sys.exit("entry.txt failed the gate: blank or over the cap")


if __name__ == "__main__":
    main()
