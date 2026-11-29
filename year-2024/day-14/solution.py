import argparse
import math
import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Robot:
    x: int
    y: int
    vx: int
    vy: int


def parse_robots(text: str) -> list[Robot]:
    robots = []
    for line_number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        match = re.fullmatch(r"p=(\d+),(\d+) v=(-?\d+),(-?\d+)", line.strip())
        if match is None:
            raise ValueError(f"Invalid robot on line {line_number}: {line!r}")
        robots.append(Robot(*(int(value) for value in match.groups())))
    if not robots:
        raise ValueError("Input must contain at least one robot.")
    return robots


def positions_at(
    robots: list[Robot], seconds: int, width: int, height: int
) -> list[tuple[int, int]]:
    return [
        (
            (robot.x + seconds * robot.vx) % width,
            (robot.y + seconds * robot.vy) % height,
        )
        for robot in robots
    ]


def safety_factor(
    robots: list[Robot], width: int, height: int, seconds: int = 100
) -> int:
    middle_x, middle_y = width // 2, height // 2
    quadrants = [0, 0, 0, 0]
    for x, y in positions_at(robots, seconds, width, height):
        if x == middle_x or y == middle_y:
            continue
        quadrant = (y > middle_y) * 2 + (x > middle_x)
        quadrants[quadrant] += 1
    return math.prod(quadrants)


def tree_time(robots: list[Robot], width: int, height: int) -> int:
    """Find the earliest frame with the most neighboring occupied tiles.

    The tree is the unique maximum for this puzzle input; render to verify it.
    """
    best_time, best_score = 0, -1
    # Every position repeats after at most lcm(width, height) seconds.
    for seconds in range(math.lcm(width, height)):
        occupied = set(positions_at(robots, seconds, width, height))
        score = sum(
            ((x + 1, y) in occupied) + ((x, y + 1) in occupied)
            for x, y in occupied
        )
        if score > best_score:
            best_time, best_score = seconds, score
    return best_time


def render(robots: list[Robot], seconds: int, width: int, height: int) -> str:
    occupied = set(positions_at(robots, seconds, width, height))
    return "\n".join(
        "".join("#" if (x, y) in occupied else "." for x in range(width))
        for y in range(height)
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 14")
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    parser.add_argument("--width", type=int, default=101)
    parser.add_argument("--height", type=int, default=103)
    parser.add_argument("--seconds", type=int, default=100, help="Part 1 time")
    parser.add_argument("--render", action="store_true", help="Display the tree frame")
    args = parser.parse_args()
    if any(size <= 0 or size % 2 == 0 for size in (args.width, args.height)):
        parser.error("Width and height must be positive odd numbers.")
    if args.seconds < 0:
        parser.error("Seconds must be nonnegative.")
    try:
        robots = parse_robots(args.input.read_text())
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print(f"Part 1: {safety_factor(robots, args.width, args.height, args.seconds)}")
    seconds = tree_time(robots, args.width, args.height)
    print(f"Part 2: {seconds}")
    if args.render:
        print(render(robots, seconds, args.width, args.height))


if __name__ == "__main__":
    main()
