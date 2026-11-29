import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


Position = tuple[int, int]
DIRECTIONS = {"^": (0, -1), "v": (0, 1), "<": (-1, 0), ">": (1, 0)}


@dataclass
class Warehouse:
    width: int
    height: int
    walls: set[Position]
    boxes: set[Position]
    robot: Position
    box_width: int = 1

    def box_at(self, position: Position) -> Optional[Position]:
        x, y = position
        for offset in range(self.box_width):
            anchor = x - offset, y
            if anchor in self.boxes:
                return anchor
        return None

    def move(self, direction: str) -> None:
        dx, dy = DIRECTIONS[direction]
        target = self.robot[0] + dx, self.robot[1] + dy
        if target in self.walls:
            return
        first = self.box_at(target)
        pending = [] if first is None else [first]
        pushing = set(pending)
        while pending:
            x, y = pending.pop()
            for offset in range(self.box_width):
                destination = x + offset + dx, y + dy
                if destination in self.walls:
                    return
                other = self.box_at(destination)
                if other is not None and other not in pushing:
                    pushing.add(other)
                    pending.append(other)
        # Commit only after every dependent box can move; old cells may overlap.
        self.boxes.difference_update(pushing)
        self.boxes.update((x + dx, y + dy) for x, y in pushing)
        self.robot = target

    def run(self, moves: str) -> None:
        for direction in moves:
            self.move(direction)

    def gps_sum(self) -> int:
        return sum(100 * y + x for x, y in self.boxes)

    def render(self) -> str:
        grid = [["."] * self.width for _ in range(self.height)]
        for x, y in self.walls:
            grid[y][x] = "#"
        box_tiles = "O" if self.box_width == 1 else "[]"
        for x, y in self.boxes:
            for offset, tile in enumerate(box_tiles):
                grid[y][x + offset] = tile
        x, y = self.robot
        grid[y][x] = "@"
        return "\n".join("".join(row) for row in grid)


def parse_input(text: str, wide: bool = False) -> tuple[Warehouse, str]:
    lines = text.splitlines()
    try:
        separator = lines.index("")
    except ValueError:
        raise ValueError("Separate the map and moves with a blank line.") from None
    rows = lines[:separator]
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("The map must be nonempty and rectangular.")
    if any(tile not in "#.O@" for row in rows for tile in row):
        raise ValueError("The map contains an invalid tile.")
    width, height = len(rows[0]), len(rows)
    if (
        rows[0] != "#" * width
        or rows[-1] != "#" * width
        or any(row[0] != "#" or row[-1] != "#" for row in rows)
    ):
        raise ValueError("The map must be enclosed by walls.")
    scale = 2 if wide else 1
    walls: set[Position] = set()
    boxes: set[Position] = set()
    robots: list[Position] = []
    for y, row in enumerate(rows):
        for x, tile in enumerate(row):
            if tile == "#":
                walls.update((scale * x + offset, y) for offset in range(scale))
            elif tile == "O":
                boxes.add((scale * x, y))
            elif tile == "@":
                robots.append((scale * x, y))
    if len(robots) != 1:
        raise ValueError("The map must contain exactly one robot.")
    moves = "".join(lines[separator + 1:])
    if any(direction not in DIRECTIONS for direction in moves):
        raise ValueError("Moves may only contain ^, v, <, >, and newlines.")
    return Warehouse(width * scale, height, walls, boxes, robots[0], scale), moves


def simulate(text: str, wide: bool = False) -> Warehouse:
    warehouse, moves = parse_input(text, wide=wide)
    warehouse.run(moves)
    return warehouse


def part1(text: str) -> int:
    return simulate(text).gps_sum()


def part2(text: str) -> int:
    return simulate(text, wide=True).gps_sum()


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 15")
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    parser.add_argument(
        "--render", action="store_true", help="Display each selected part's final map"
    )
    args = parser.parse_args()
    try:
        text = args.input.read_text()
        results = []
        if args.part in ("1", "both"):
            results.append((1, simulate(text)))
        if args.part in ("2", "both"):
            results.append((2, simulate(text, wide=True)))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for part, warehouse in results:
        print(f"Part {part}: {warehouse.gps_sum()}")
        if args.render:
            print(warehouse.render())


if __name__ == "__main__":
    main()
