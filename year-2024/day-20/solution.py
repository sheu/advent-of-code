import argparse
from collections import deque
from dataclasses import dataclass
from pathlib import Path


Position = tuple[int, int]
DIRECTIONS = ((1, 0), (-1, 0), (0, 1), (0, -1))


@dataclass(frozen=True)
class Track:
    rows: tuple[str, ...]
    tiles: frozenset[Position]
    start: Position
    end: Position


def parse_input(text: str) -> Track:
    rows = tuple(text.splitlines())
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("The racetrack must be nonempty and rectangular.")
    if any(tile not in "#.SE" for row in rows for tile in row):
        raise ValueError("The racetrack contains an invalid tile.")
    starts, ends = [], []
    tiles = set()
    for y, row in enumerate(rows):
        for x, tile in enumerate(row):
            if tile != "#":
                tiles.add((x, y))
            if tile == "S":
                starts.append((x, y))
            elif tile == "E":
                ends.append((x, y))
    if len(starts) != 1 or len(ends) != 1:
        raise ValueError("The racetrack must contain exactly one S and one E.")
    return Track(rows, frozenset(tiles), starts[0], ends[0])


def distance_map(track: Track, source: Position) -> dict[Position, int]:
    distances = {source: 0}
    queue = deque([source])
    while queue:
        x, y = queue.popleft()
        for dx, dy in DIRECTIONS:
            neighbor = x + dx, y + dy
            if neighbor in track.tiles and neighbor not in distances:
                distances[neighbor] = distances[(x, y)] + 1
                queue.append(neighbor)
    return distances


def count_cheats(track: Track, duration: int = 2, min_saving: int = 100) -> int:
    if duration <= 0 or min_saving <= 0:
        raise ValueError("Cheat duration and minimum saving must be positive.")
    from_start = distance_map(track, track.start)
    baseline = from_start.get(track.end)
    if baseline is None:
        raise ValueError("The end tile is unreachable without cheating.")
    to_end = distance_map(track, track.end)
    offsets = [
        (dx, dy, abs(dx) + abs(dy))
        for dx in range(-duration, duration + 1)
        for dy in range(-duration, duration + 1)
        if 0 < abs(dx) + abs(dy) <= duration
    ]
    total = 0
    for (x, y), elapsed in from_start.items():
        for dx, dy, cost in offsets:
            remaining = to_end.get((x + dx, y + dy))
            if remaining is not None:
                saving = baseline - (elapsed + cost + remaining)
                if saving >= min_saving:
                    total += 1
    return total


def part1(text: str, min_saving: int = 100) -> int:
    return count_cheats(parse_input(text), duration=2, min_saving=min_saving)


def part2(text: str, min_saving: int = 100) -> int:
    return count_cheats(parse_input(text), duration=20, min_saving=min_saving)


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 20")
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    parser.add_argument("--min-saving", type=int, default=100)
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    args = parser.parse_args()
    try:
        text = args.input.read_text()
        answers = []
        if args.part in ("1", "both"):
            answers.append((1, part1(text, args.min_saving)))
        if args.part in ("2", "both"):
            answers.append((2, part2(text, args.min_saving)))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for part, answer in answers:
        print(f"Part {part}: {answer}")


if __name__ == "__main__":
    main()
