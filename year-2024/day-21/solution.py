import argparse
import heapq
import re
from functools import cache
from pathlib import Path


KEYPADS = {
    "numeric": {
        key: (x, y) for y, row in enumerate(("789", "456", "123", " 0A"))
        for x, key in enumerate(row) if key != " "
    },
    "directional": {
        key: (x, y) for y, row in enumerate((" ^A", "<v>"))
        for x, key in enumerate(row) if key != " "
    },
}
MOVES = (("<", -1, 0), (">", 1, 0), ("^", 0, -1), ("v", 0, 1))


def parse_input(text: str) -> tuple[str, ...]:
    codes = tuple(text.splitlines())
    if not codes or any(re.fullmatch(r"\d+A", code) is None for code in codes):
        raise ValueError("Each code must contain digits followed by A.")
    return codes


@cache
def transition_cost(pad: str, start: str, target: str, depth: int) -> int:
    if depth < 0:
        raise ValueError("Robot depth must be nonnegative.")
    positions = KEYPADS[pad]
    keys = {position: key for key, position in positions.items()}
    distances = {(start, "A"): 0}
    queue = [(0, start, "A")]
    while queue:
        cost, key, previous = heapq.heappop(queue)
        if distances[(key, previous)] != cost:
            continue
        x, y = positions[key]
        for arrow, dx, dy in MOVES:
            neighbor = keys.get((x + dx, y + dy))
            if neighbor is None:
                continue
            press = 1 if depth == 0 else transition_cost(
                "directional", previous, arrow, depth - 1
            )
            state = neighbor, arrow
            candidate = cost + press
            known = distances.get(state)
            if known is None or candidate < known:
                distances[state] = candidate
                heapq.heappush(queue, (candidate, *state))
    return min(
        cost + (1 if depth == 0 else transition_cost(
            "directional", previous, "A", depth - 1
        ))
        for (key, previous), cost in distances.items() if key == target
    )


def code_length(code: str, robots: int = 2) -> int:
    if robots < 0:
        raise ValueError("Robot count must be nonnegative.")
    return sum(
        transition_cost("numeric", start, end, robots)
        for start, end in zip("A" + code, code)
    )


def complexity(text: str, robots: int = 2) -> int:
    return sum(code_length(code, robots) * int(code[:-1]) for code in parse_input(text))


def part1(text: str) -> int:
    return complexity(text, robots=2)


def part2(text: str) -> int:
    return complexity(text, robots=25)


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 21")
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
