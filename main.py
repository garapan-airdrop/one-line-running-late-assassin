"""Write the one-line late excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my cat threw up inside my left shoe "
    "with the precision of a tiny, furry assassin."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
