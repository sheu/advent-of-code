import argparse
from collections import Counter
from math import prod
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2026, Day 1")
    parser.add_argument("input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt"))
    args = parser.parse_args()

    try:
        text = args.input.read_text()
        numbers = [int(line) for line in text.splitlines()]
        frequencies = Counter(numbers)
        result = prod(number for number, count in frequencies.most_common(3))
        result2 = prod(number for number, count in frequencies.most_common()[:-4:-1])
    except OSError as error:
        parser.error(str(error))

    print(result, result2, end="")


if __name__ == "__main__":
    main()
