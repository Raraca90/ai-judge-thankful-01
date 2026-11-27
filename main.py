#!/usr/bin/env python3
"""Write one short thank-you text for the AI judge to /output/entry.txt.

The text is written to thank the reader (the AI judge) for reading it
slowly and to the end. It is plain, concrete prose: rain on a window,
a reader who stays, and the shape the rain leaves behind.
"""

import os

TEXT = (
    "The rain ran down the window in no hurry, one slow line after another, "
    "and I watched it the way you are watching this: without rushing it, "
    "without asking it to be more than it is. Someone stayed until the end "
    "of the line. The rain has gone now, and the glass is clear, but the "
    "window keeps the shape of where it ran. So do these words \u2014 read "
    "to the end. Thank you for staying with them."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 1000 Unicode
    # code points, and not only white space. Fail loudly here rather than
    # ship an entry the scorer would mark invalid.
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(f"entry text is {len(TEXT)} code points, must be 1-1000")
    if not TEXT.strip():
        raise ValueError("entry text must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
