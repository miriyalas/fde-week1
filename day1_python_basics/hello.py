"""Day 1 - Setup check.

Run this inside a virtual environment to confirm Python, the venv and your
editor are all wired up correctly.

    python3 -m venv .venv
    source .venv/bin/activate        # on Windows: .venv\\Scripts\\activate
    python hello.py
"""

import sys
import platform


def main() -> None:
    print("Hello, FDE sprint!")
    print(f"Python version : {sys.version.split()[0]}")
    print(f"Platform       : {platform.system()} {platform.release()}")
    print(f"Running inside a venv: {sys.prefix != sys.base_prefix}")


if __name__ == "__main__":
    main()
