import argparse
import re
from pathlib import Path


def parse_input(text: str) -> tuple[tuple[str, ...], tuple[str, ...]]:
    sections = text.strip().replace("\r\n", "\n").split("\n\n", 1)
    if len(sections) != 2:
        raise ValueError("Separate towel patterns and designs with a blank line.")
    patterns = tuple(dict.fromkeys(pattern.strip() for pattern in sections[0].split(",")))
    designs = tuple(line.strip() for line in sections[1].splitlines())
    if not patterns or any(re.fullmatch(r"[wubrg]+", pattern) is None for pattern in patterns):
        raise ValueError("Towel patterns must be nonempty strings using only w, u, b, r, g.")
    if not designs or any(re.fullmatch(r"[wubrg]+", design) is None for design in designs):
        raise ValueError("Designs must be nonempty strings using only w, u, b, r, g.")
    return patterns, designs


def count_arrangements(design: str, patterns: tuple[str, ...]) -> int:
    ways = [0] * (len(design) + 1)
    ways[0] = 1
    for start in range(len(design)):
        if not ways[start]:
            continue
        for pattern in patterns:
            if design.startswith(pattern, start):
                end = start + len(pattern)
                ways[end] += ways[start]
    return ways[-1]


def can_make(design: str, patterns: tuple[str, ...]) -> bool:
    return count_arrangements(design, patterns) > 0


def solve(text: str) -> tuple[int, int]:
    patterns, designs = parse_input(text)
    counts = [count_arrangements(design, patterns) for design in designs]
    return sum(count > 0 for count in counts), sum(counts)


def part1(text: str) -> int:
    return solve(text)[0]


def part2(text: str) -> int:
    return solve(text)[1]


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 19")
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    args = parser.parse_args()
    try:
        possible, arrangements = solve(args.input.read_text())
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.part in ("1", "both"):
        print(f"Part 1: {possible}")
    if args.part in ("2", "both"):
        print(f"Part 2: {arrangements}")


if __name__ == "__main__":
    main()
