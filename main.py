"""Write a one-line dog's Yelp review of living with its owner.

The review is fixed and deterministic: running this module always
produces the same single line in entry.txt.
"""

import os
from pathlib import Path

ENTRY = "3/5 stars. Every morning Ben pushes the floor away on the blue mat until he groans, then yells when I stand on his back to help; rude host, will return because he lets me lick his salty knees."


def main():
    # Resolve the output directory, creating it when needed, then
    # write the entry followed by a single trailing newline.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
