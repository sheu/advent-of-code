import argparse
import re
from collections import deque
from pathlib import Path
from typing import Optional


Position = tuple[int, int]


def parse_input(text: str, size: int = 71) -> tuple[Position, ...]:
    if size <= 0:
        raise ValueError("Grid size must be positive.")
    positions = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        match = re.fullmatch(r"(\d+),(\d+)", line.strip())
        if match is None:
            raise ValueError(f"Invalid byte coordinate on line {line_number}.")
        x, y = map(int, match.groups())
        if x >= size or y >= size:
            raise ValueError(f"Byte coordinate on line {line_number} is outside the grid.")
        positions.append((x, y))
    if not positions:
        raise ValueError("Input must contain at least one byte coordinate.")
    return tuple(positions)


def shortest_path(size: int, blocked: set[Position]) -> Optional[int]:
    if size <= 0:
        raise ValueError("Grid size must be positive.")
    start, end = (0, 0), (size - 1, size - 1)
    if start in blocked or end in blocked:
        return None
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        (x, y), distance = queue.popleft()
        if (x, y) == end:
            return distance
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            neighbor = x + dx, y + dy
            nx, ny = neighbor
            if (
                0 <= nx < size
                and 0 <= ny < size
                and neighbor not in blocked
                and neighbor not in visited
            ):
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))
    return None


def part1(text: str, size: int = 71, fallen: int = 1024) -> int:
    positions = parse_input(text, size)
    if not 0 <= fallen <= len(positions):
        raise ValueError(f"Byte count must be between 0 and {len(positions)}.")
    distance = shortest_path(size, set(positions[:fallen]))
    if distance is None:
        raise ValueError(f"The exit is unreachable after {fallen} bytes.")
    return distance


def first_blocking_count(positions: tuple[Position, ...], size: int) -> int:
    if shortest_path(size, set(positions)) is not None:
        raise ValueError("The exit remains reachable after every byte.")
    reachable, blocked = 0, len(positions)
    while blocked - reachable > 1:
        middle = (reachable + blocked) // 2
        if shortest_path(size, set(positions[:middle])) is None:
            blocked = middle
        else:
            reachable = middle
    return blocked


def part2(text: str, size: int = 71) -> str:
    positions = parse_input(text, size)
    count = first_blocking_count(positions, size)
    x, y = positions[count - 1]
    return f"{x},{y}"


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 18")
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    parser.add_argument("--size", type=int, default=71, help="Grid width and height")
    parser.add_argument(
        "--bytes", type=int, default=1024, dest="fallen", help="Fallen bytes for Part 1"
    )
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    args = parser.parse_args()
    try:
        text = args.input.read_text()
        answers = []
        if args.part in ("1", "both"):
            answers.append((1, str(part1(text, args.size, args.fallen))))
        if args.part in ("2", "both"):
            answers.append((2, part2(text, args.size)))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for part, answer in answers:
        print(f"Part {part}: {answer}")


if __name__ == "__main__":
    main()
