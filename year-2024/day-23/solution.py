import argparse
import re
from pathlib import Path


Graph = dict[str, set[str]]


def parse_input(text: str) -> Graph:
    graph: Graph = {}
    for line in text.splitlines():
        match = re.fullmatch(r"([a-z]+)-([a-z]+)", line)
        if match is None or match.group(1) == match.group(2):
            raise ValueError("Connections must join two different lowercase computer names.")
        a, b = match.groups()
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set()).add(a)
    if not graph:
        raise ValueError("The network must contain at least one connection.")
    return graph


def part1(text: str) -> int:
    graph = parse_input(text)
    return sum(
        1 for a in graph for b in graph[a] if b > a
        for c in graph[a] & graph[b]
        if c > b and any(name.startswith("t") for name in (a, b, c))
    )


def maximum_clique(graph: Graph) -> tuple[str, ...]:
    best: tuple[str, ...] = ()

    def search(clique: set[str], candidates: set[str], excluded: set[str]) -> None:
        nonlocal best
        if len(clique) + len(candidates) < len(best):
            return
        if not candidates and not excluded:
            result = tuple(sorted(clique))
            if len(result) > len(best) or (len(result) == len(best) and result < best):
                best = result
            return
        pivot = max(candidates | excluded, key=lambda v: len(candidates & graph[v]))
        for vertex in sorted(candidates - graph[pivot]):
            search(clique | {vertex}, candidates & graph[vertex], excluded & graph[vertex])
            candidates.remove(vertex)
            excluded.add(vertex)

    search(set(), set(graph), set())
    return best


def part2(text: str) -> str:
    return ",".join(maximum_clique(parse_input(text)))


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 23")
    parser.add_argument("input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt"))
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    args = parser.parse_args()
    try:
        text = args.input.read_text()
        answers = []
        if args.part in ("1", "both"):
            answers.append((1, str(part1(text))))
        if args.part in ("2", "both"):
            answers.append((2, part2(text)))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for part, answer in answers:
        print(f"Part {part}: {answer}")


if __name__ == "__main__":
    main()
