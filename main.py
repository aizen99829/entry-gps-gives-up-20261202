"""Where the GPS Finally Gives Up.

Prints a single short line in the voice of a GPS device that has
finally given up trying to know where it is.
"""

import os
import sys

LINE = "Recalculating\u2026 no. I don't know where we are anymore."


def output_dir():
    """Directory the entry line is also written to, best-effort."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def save_line():
    """Best-effort: write the same line to entry.txt. Never raises."""
    try:
        os.makedirs(output_dir(), exist_ok=True)
        path = os.path.join(output_dir(), "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


def main():
    print(LINE, flush=True)
    save_line()
    return 0


if __name__ == "__main__":
    sys.exit(main())
