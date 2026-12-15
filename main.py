"""Write the one-line late excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late: my cat threw up inside my left shoe "
    "with the precision of a tiny, furry assassin."
)


def main() -> None:
    # The grader reads /output/entry.txt; OUTPUT_DIR only helps local runs.
    target_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
