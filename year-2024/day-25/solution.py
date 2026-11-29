import argparse
from pathlib import Path


Profile = tuple[int, ...]


def parse_input(text: str) -> tuple[tuple[Profile, ...], tuple[Profile, ...]]:
    blocks = text.strip().replace("\r\n", "\n").split("\n\n")
    locks, keys = [], []
    for block in blocks:
        rows = block.splitlines()
        if len(rows) != 7 or any(len(row) != 5 or set(row) - {"#", "."} for row in rows):
            raise ValueError("Each schematic must contain seven rows of five # or . cells.")
        if rows[0] == "#####" and rows[-1] == ".....":
            destination = locks
            ordered = rows
        elif rows[0] == "....." and rows[-1] == "#####":
            destination = keys
            ordered = rows[::-1]
        else:
            raise ValueError("A schematic must have opposite filled and empty end rows.")
        for column in range(5):
            cells = "".join(row[column] for row in ordered)
            if "#." not in cells or "#" in cells[cells.index("."):]:
                raise ValueError("Schematic columns must be contiguous.")
        destination.append(tuple(sum(row[x] == "#" for row in rows) - 1 for x in range(5)))
    return tuple(locks), tuple(keys)


def part1(text: str) -> int:
    locks, keys = parse_input(text)
    return sum(all(a + b <= 5 for a, b in zip(lock, key)) for lock in locks for key in keys)


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 25")
    parser.add_argument("input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt"))
    args = parser.parse_args()
    try:
        answer = part1(args.input.read_text())
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Part 1: {answer}")


if __name__ == "__main__":
    main()
