import argparse
import operator
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


OPERATIONS = {"AND": operator.and_, "OR": operator.or_, "XOR": operator.xor}


@dataclass(frozen=True)
class Gate:
    left: str
    operation: str
    right: str


def parse_input(text: str) -> tuple[dict[str, int], dict[str, Gate]]:
    sections = text.strip().split("\n\n", 1)
    if len(sections) != 2:
        raise ValueError("Separate initial wires and gates with a blank line.")
    values: dict[str, int] = {}
    gates: dict[str, Gate] = {}
    for line in sections[0].splitlines():
        match = re.fullmatch(r"([a-z0-9]+): ([01])", line)
        if match is None or match.group(1) in values:
            raise ValueError("Invalid or duplicate initial wire.")
        values[match.group(1)] = int(match.group(2))
    for line in sections[1].splitlines():
        match = re.fullmatch(r"([a-z0-9]+) (AND|OR|XOR) ([a-z0-9]+) -> ([a-z0-9]+)", line)
        if match is None:
            raise ValueError("Invalid gate definition.")
        left, operation, right, output = match.groups()
        if output in values or output in gates:
            raise ValueError(f"Duplicate driver for wire {output}.")
        gates[output] = Gate(left, operation, right)
    if not gates:
        raise ValueError("The circuit must contain gates.")
    return values, gates


def evaluate(initial: dict[str, int], gates: dict[str, Gate]) -> dict[str, int]:
    values = dict(initial)
    active: set[str] = set()

    def value(wire: str) -> int:
        if wire in values:
            return values[wire]
        if wire in active:
            raise ValueError(f"Circuit cycle involving {wire}.")
        gate = gates.get(wire)
        if gate is None:
            raise ValueError(f"Undefined input wire: {wire}.")
        active.add(wire)
        result = OPERATIONS[gate.operation](value(gate.left), value(gate.right))
        active.remove(wire)
        values[wire] = result
        return result

    for wire in gates:
        value(wire)
    return values


def output_value(values: dict[str, int]) -> int:
    bits: dict[int, int] = {}
    for wire, value in values.items():
        if wire.startswith("z"):
            match = re.fullmatch(r"z(\d+)", wire)
            if match is None or int(match.group(1)) in bits:
                raise ValueError("Invalid or duplicate z output bit.")
            bits[int(match.group(1))] = value
    if not bits:
        raise ValueError("The circuit has no z output bits.")
    return sum(value << index for index, value in bits.items())


def part1(text: str) -> int:
    initial, gates = parse_input(text)
    return output_value(evaluate(initial, gates))


def adder_width(initial: dict[str, int], gates: dict[str, Gate]) -> int:
    xs = {wire for wire in initial if re.fullmatch(r"x\d+", wire)}
    ys = {wire for wire in initial if re.fullmatch(r"y\d+", wire)}
    width = len(xs)
    if (
        not width
        or xs != {f"x{i:02}" for i in range(width)}
        or ys != {f"y{i:02}" for i in range(width)}
        or {wire for wire in gates if wire.startswith("z")}
        != {f"z{i:02}" for i in range(width + 1)}
        or len(gates) != 5 * width - 3
    ):
        raise ValueError("Part 2 requires a complete ripple-carry adder.")
    return width


def apply_swaps(gates: dict[str, Gate], pairs: tuple[tuple[str, str], ...]) -> dict[str, Gate]:
    result = dict(gates)
    used: set[str] = set()
    for left, right in pairs:
        if left == right or left in used or right in used or left not in gates or right not in gates:
            raise ValueError("Swaps must join distinct, disjoint gate outputs.")
        result[left], result[right] = result[right], result[left]
        used.update((left, right))
    return result


def repair_options(
    gates: dict[str, Gate], width: int
) -> Optional[tuple[tuple[str, str], ...]]:
    lookup = {}
    for output, gate in gates.items():
        key = gate.operation, tuple(sorted((gate.left, gate.right)))
        if key in lookup:
            raise ValueError("Part 2 requires unique ripple-carry gate expressions.")
        lookup[key] = output

    def find(operation: str, left: str, right: str) -> Optional[str]:
        return lookup.get((operation, tuple(sorted((left, right)))))

    def missing(operation: str, left: str, right: str) -> tuple[tuple[str, str], ...]:
        proposals: dict[tuple[str, str], int] = {}
        for (op, inputs), _ in lookup.items():
            if op != operation or any(wire not in gates for wire in inputs):
                continue
            if operation == "XOR" and ("AND", inputs) not in lookup:
                continue
            shared = len({left, right} & set(inputs))
            for old in (left, right):
                for new in inputs:
                    if old != new:
                        pair = tuple(sorted((old, new)))
                        proposals[pair] = max(shared, proposals.get(pair, -1))
        return tuple(sorted(proposals, key=lambda pair: (-proposals[pair], pair)))

    sum_zero = find("XOR", "x00", "y00")
    carry = find("AND", "x00", "y00")
    if sum_zero is None or carry is None:
        return ()
    if sum_zero != "z00":
        return ((sum_zero, "z00"),)
    for bit in range(1, width):
        propagate = find("XOR", f"x{bit:02}", f"y{bit:02}")
        generate = find("AND", f"x{bit:02}", f"y{bit:02}")
        if propagate is None or generate is None:
            return ()
        total = find("XOR", propagate, carry)
        through = find("AND", propagate, carry)
        if total is None or through is None:
            return missing("XOR", propagate, carry)
        if total != f"z{bit:02}":
            return ((total, f"z{bit:02}"),)
        next_carry = find("OR", generate, through)
        if next_carry is None:
            return missing("OR", generate, through)
        carry = next_carry
    if carry != f"z{width:02}":
        return ((carry, f"z{width:02}"),)
    return None


def repair_adder(
    initial: dict[str, int], gates: dict[str, Gate], swaps: int = 4
) -> tuple[tuple[str, str], ...]:
    if swaps < 0:
        raise ValueError("Swap count must be nonnegative.")
    width = adder_width(initial, gates)
    visited: set[tuple[tuple[str, str], ...]] = set()

    def search(
        current: dict[str, Gate], pairs: tuple[tuple[str, str], ...], used: set[str]
    ) -> Optional[tuple[tuple[str, str], ...]]:
        signature = tuple(sorted(tuple(sorted(pair)) for pair in pairs))
        if signature in visited:
            return None
        visited.add(signature)
        options = repair_options(current, width)
        if options is None:
            return pairs if len(pairs) == swaps else None
        if len(pairs) == swaps:
            return None
        for left, right in options:
            if left in used or right in used or left not in current or right not in current:
                continue
            result = search(
                apply_swaps(current, ((left, right),)),
                pairs + ((left, right),), used | {left, right},
            )
            if result is not None:
                return result
        return None

    result = search(gates, (), set())
    if result is None:
        raise ValueError(f"No verified ripple-carry repair with {swaps} disjoint swaps.")
    return result


def part2(text: str) -> str:
    initial, gates = parse_input(text)
    pairs = repair_adder(initial, gates)
    return ",".join(sorted(wire for pair in pairs for wire in pair))


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 24")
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
