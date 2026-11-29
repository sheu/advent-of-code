import argparse
import re
from dataclasses import dataclass, field
from pathlib import Path


def divide_by_power_of_two(value: int, exponent: int) -> int:
    if exponent < 0:
        return value << -exponent
    quotient = abs(value) >> exponent
    return -quotient if value < 0 else quotient


@dataclass
class Computer:
    a: int
    b: int
    c: int
    program: tuple[int, ...]
    pointer: int = 0
    output: list[int] = field(default_factory=list)

    def combo(self, operand: int) -> int:
        if 0 <= operand <= 3:
            return operand
        if operand == 4:
            return self.a
        if operand == 5:
            return self.b
        if operand == 6:
            return self.c
        raise ValueError(f"Invalid or reserved combo operand: {operand}.")

    def step(self) -> bool:
        if self.pointer >= len(self.program):
            return False
        if self.pointer + 1 >= len(self.program):
            raise ValueError(f"Missing operand at instruction pointer {self.pointer}.")
        opcode, operand = self.program[self.pointer:self.pointer + 2]
        self.pointer += 2
        if opcode == 0:
            self.a = divide_by_power_of_two(self.a, self.combo(operand))
        elif opcode == 1:
            self.b ^= operand
        elif opcode == 2:
            self.b = self.combo(operand) % 8
        elif opcode == 3:
            if self.a != 0:
                self.pointer = operand
        elif opcode == 4:
            self.b ^= self.c
        elif opcode == 5:
            self.output.append(self.combo(operand) % 8)
        elif opcode == 6:
            self.b = divide_by_power_of_two(self.a, self.combo(operand))
        elif opcode == 7:
            self.c = divide_by_power_of_two(self.a, self.combo(operand))
        else:
            raise ValueError(f"Invalid opcode: {opcode}.")
        return True

    def run(self) -> tuple[int, ...]:
        visited: set[tuple[int, int, int, int]] = set()
        while self.pointer < len(self.program):
            state = self.pointer, self.a, self.b, self.c
            if state in visited:
                raise ValueError("The program entered a cycle and cannot halt.")
            visited.add(state)
            self.step()
        return tuple(self.output)


def parse_input(text: str) -> Computer:
    normalized = text.strip().replace("\r\n", "\n")
    match = re.fullmatch(
        r"Register A: (-?\d+)\n"
        r"Register B: (-?\d+)\n"
        r"Register C: (-?\d+)\n\n"
        r"Program: ([0-7](?:,[0-7])*)",
        normalized,
    )
    if match is None:
        raise ValueError(
            "Expected registers A, B, C and a comma-separated program of values 0 to 7."
        )
    a, b, c, program = match.groups()
    return Computer(int(a), int(b), int(c), tuple(map(int, program.split(","))))


def part1(text: str) -> str:
    return ",".join(map(str, parse_input(text).run()))


def validate_octal_loop(program: tuple[int, ...]) -> None:
    instructions = tuple(zip(program[::2], program[1::2]))
    if (
        len(program) % 2
        or not instructions
        or instructions[-1] != (3, 0)
        or any(opcode == 3 for opcode, _ in instructions[:-1])
    ):
        raise ValueError("Part 2 requires one straight-line loop ending in jnz 0.")
    body = instructions[:-1]
    if (
        sum(opcode == 0 for opcode, _ in body) != 1
        or (0, 3) not in body
        or sum(opcode == 5 for opcode, _ in body) != 1
    ):
        raise ValueError("Part 2 requires exactly one adv 3 and one out per loop.")
    written: set[str] = set()
    for opcode, operand in body:
        reads: set[str] = set()
        if opcode in (0, 2, 5, 6, 7):
            if operand == 7:
                raise ValueError("Invalid or reserved combo operand: 7.")
            if operand in (5, 6):
                reads.add("B" if operand == 5 else "C")
        if opcode in (1, 4):
            reads.add("B")
        if opcode == 4:
            reads.add("C")
        if not reads <= written:
            raise ValueError(
                "Part 2 requires B and C to be overwritten before being read each loop."
            )
        if opcode in (1, 2, 4, 6):
            written.add("B")
        elif opcode == 7:
            written.add("C")


def find_quine(computer: Computer) -> int:
    validate_octal_loop(computer.program)
    candidates = {0}
    for length in range(1, len(computer.program) + 1):
        suffix = computer.program[-length:]
        matches = set()
        for prefix in candidates:
            for digit in range(8):
                candidate = prefix * 8 + digit
                trial = Computer(candidate, computer.b, computer.c, computer.program)
                if trial.run() == suffix:
                    matches.add(candidate)
        if not matches:
            raise ValueError(f"No register A matches the last {length} program values.")
        candidates = matches
    positive = [candidate for candidate in candidates if candidate > 0]
    if not positive:
        raise ValueError("No positive register A produces a copy of the program.")
    return min(positive)


def part2(text: str) -> int:
    return find_quine(parse_input(text))


def main() -> None:
    parser = argparse.ArgumentParser(description="Advent of Code 2024, Day 17")
    parser.add_argument(
        "input", nargs="?", type=Path, default=Path(__file__).with_name("input.txt")
    )
    parser.add_argument("--part", choices=("1", "2", "both"), default="both")
    args = parser.parse_args()
    try:
        text = args.input.read_text()
        answers = []
        if args.part in ("1", "both"):
            answers.append((1, part1(text)))
        if args.part in ("2", "both"):
            answers.append((2, str(part2(text))))
    except (OSError, ValueError) as error:
        parser.error(str(error))
    for part, answer in answers:
        print(f"Part {part}: {answer}")


if __name__ == "__main__":
    main()
