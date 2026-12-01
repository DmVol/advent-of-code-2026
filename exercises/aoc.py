"""Read Advent of Code puzzle inputs from exercises/input/.

Usage:
    from aoc import get_input
    data = get_input(1)          # contents of input/input_day1.txt
    lines = get_input(1).splitlines()

Any file in the input folder whose name contains `day<N>` (e.g. input_day1.txt,
day01.txt) is matched; `day1` will not match `day10`.
"""

import re
from pathlib import Path

INPUT_DIR = Path(__file__).resolve().parent / "input"


def get_input(day: int) -> str:
    """Return the contents of the input file for `day`."""
    pattern = re.compile(rf"day0*{day}(?!\d)", re.IGNORECASE)
    matches = [p for p in INPUT_DIR.iterdir() if p.is_file() and pattern.search(p.stem)]
    if not matches:
        raise FileNotFoundError(f"No input file for day {day} in {INPUT_DIR}")
    if len(matches) > 1:
        names = [p.name for p in matches]
        raise RuntimeError(f"Multiple input files for day {day}: {names}")
    return matches[0].read_text(encoding="utf-8")


if __name__ == "__main__":
    import sys

    print(get_input(int(sys.argv[1])), end="")
