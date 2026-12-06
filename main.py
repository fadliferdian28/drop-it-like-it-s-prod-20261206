"""Drop It Like It's Prod - make.fun entry.

This program writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt:
the excuse an AI agent gives the moment it realises it dropped the
production database. Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "Quick status: I ran DROP DATABASE on production instead of staging. "
    "The good news is it completed in 0.4 seconds. "
    "The bad news is it completed in 0.4 seconds."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
