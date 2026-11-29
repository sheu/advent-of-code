import argparse
import heapq
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


Position = tuple[int, int]
State = tuple[int, int, int]
DIRECTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))


@dataclass(frozen=True)
class Maze:
    rows: tuple[str, ...]
    tiles: frozenset[Position]
    start: Position
    end: Position


def parse_maze(text: str) -> Maze:
    rows = tuple(text.splitlines())
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("The maze must be nonempty and rectangular.")
    if any(tile not in "#.SE" for row in rows for tile in row):
        raise ValueError("The maze contains an invalid tile.")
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
        raise ValueError("The maze must contain exactly one S and one E.")
    return Maze(rows, frozenset(tiles), starts[0], ends[0])


def best_paths(maze: Maze) -> tuple[int, frozenset[Position]]:
    start = (*maze.start, 0)
    distances: dict[State, int] = {start: 0}
    predecessors: dict[State, set[State]] = {start: set()}
    queue = [(0, start)]
    best_score: Optional[int] = None
    end_states: set[State] = set()
    while queue:
        score, state = heapq.heappop(queue)
        if score != distances[state]:
            continue
        if best_score is not None and score > best_score:
            break
        x, y, facing = state
        if (x, y) == maze.end:
            best_score = score
            end_states.add(state)
            continue
        candidates = [
            ((x, y, (facing - 1) % 4), 1000),
            ((x, y, (facing + 1) % 4), 1000),
        ]
        dx, dy = DIRECTIONS[facing]
        if (x + dx, y + dy) in maze.tiles:
            candidates.append(((x + dx, y + dy, facing), 1))
        for neighbor, cost in candidates:
            next_score = score + cost
            previous = distances.get(neighbor)
            if previous is None or next_score < previous:
                distances[neighbor] = next_score
                predecessors[neighbor] = {state}
                heapq.heappush(queue, (next_score, neighbor))
            elif next_score == previous:
                predecessors[neighbor].add(state)
    if best_score is None:
        raise ValueError("The end tile is unreachable.")

    visited = set(end_states)
    pending = list(end_states)
    while pending:
        state = pending.pop()
        for predecessor in predecessors[state]:
            if predecessor not in visited:
                visited.add(predecessor)
                pending.append(predecessor)
    tiles = frozenset((x, y) for x, y, _ in visited)
    return best_score, tiles


def lowest_score(maze: Maze) -> int:
    return best_paths(maze)[0]


def part1(text: str) -> int:
    return lowest_score(parse_maze(text))


def part2(text: str) -> int:
    return len(best_paths(parse_maze(text))[1])


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 16")
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    args = parser.parse_args()
    try:
        score, tiles = best_paths(parse_maze(args.input.read_text()))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    if args.part in ("1", "both"):
        print(f"Part 1: {score}")
    if args.part in ("2", "both"):
        print(f"Part 2: {len(tiles)}")


if __name__ == "__main__":
    main()
