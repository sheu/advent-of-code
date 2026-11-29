import argparse
from collections import defaultdict
from pathlib import Path


MASK = (1 << 24) - 1


def parse_input(text: str) -> tuple[int, ...]:
    lines = text.splitlines()
    if not lines or any(not line.isascii() or not line.isdecimal() for line in lines):
        raise ValueError("Each buyer must have a nonnegative integer secret.")
    return tuple(map(int, lines))


def next_secret(secret: int) -> int:
    secret = (secret ^ (secret << 6)) & MASK
    secret = (secret ^ (secret >> 5)) & MASK
    return (secret ^ (secret << 11)) & MASK


def final_secret(secret: int, steps: int = 2000) -> int:
    if secret < 0 or steps < 0:
        raise ValueError("Secret and step count must be nonnegative.")
    for _ in range(steps):
        secret = next_secret(secret)
    return secret


def part1(text: str) -> int:
    return sum(final_secret(secret) for secret in parse_input(text))


def buyer_prices(secret: int, steps: int = 2000) -> dict[tuple[int, ...], int]:
    if secret < 0 or steps < 0:
        raise ValueError("Secret and step count must be nonnegative.")
    previous = secret % 10
    changes: tuple[int, ...] = ()
    prices: dict[tuple[int, ...], int] = {}
    for _ in range(steps):
        secret = next_secret(secret)
        price = secret % 10
        changes = (*changes, price - previous)[-4:]
        if len(changes) == 4:
            prices.setdefault(changes, price)
        previous = price
    return prices


def part2(text: str) -> int:
    totals: dict[tuple[int, ...], int] = defaultdict(int)
    for secret in parse_input(text):
        for pattern, price in buyer_prices(secret).items():
            totals[pattern] += price
    return max(totals.values())


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 22")
    parser.add_argument("input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt"))
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    args = parser.parse_args()
    try:
        text = args.input.read_text()
        answers = []
        if args.part in ("1", "both"):
            answers.append((1, part1(text)))
        if args.part in ("2", "both"):
            answers.append((2, part2(text)))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for part, answer in answers:
        print(f"Part {part}: {answer}")


if __name__ == "__main__":
    main()
