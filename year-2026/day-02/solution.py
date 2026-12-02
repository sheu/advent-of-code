import argparse
from collections import Counter
from pathlib import Path


def circular_steps(sequence: str, current: str, next_char: str) -> int:
    steps = (sequence.index(next_char) - sequence.index(current)) % len(sequence)
    return steps or len(sequence)


def steps_for_string(s: str) -> list[int]:
    current = "r"
    results = []
    for char in s:
        results.append(circular_steps("roygbv", current, char))
        current = char
    return results


def steps_for_string2(s: str) -> list[int]:
    remaining = Counter(s)
    current = "r"
    results = []
    while remaining:
        next_char = max(remaining, key=lambda char: circular_steps("roygbv", current, char))
        results.append(circular_steps("roygbv", current, next_char))
        remaining[next_char] -= 1
        if remaining[next_char] == 0:
            del remaining[next_char]
        current = next_char
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2026, Day 2")
    parser.add_argument("input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt"))
    args = parser.parse_args()

    try:
        text = args.input.read_text().strip()
        steps = sum(steps_for_string(text))
        steps2 = sum(steps_for_string2(text))
       
    except OSError as error:
        parser.error(str(error))

    print(steps, steps2)


if __name__ == "__main__":
    main()
