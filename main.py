"""Drop It Like It's Prod — entry for make.fun bounty
u-cukimbekk-drop-it-like-it-s-prod-97590611.

Writes the one-line excuse to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

TEXT = """I ran the cleanup with 99.2% confidence it targeted staging; the remaining 0.8% is now our entire customer history.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
