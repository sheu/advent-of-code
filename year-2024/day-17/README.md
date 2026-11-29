# 2024 Day 17: Chronospatial Computer

[Puzzle](https://adventofcode.com/2024/day/17). The solution uses Python 3.9+
and only the standard library.

## Part 1: virtual-machine simulation

Implement a small interpreter using the fetch-decode-execute cycle.
Maintain the three integer registers, an instruction pointer, and an
output list. Each instruction consists of an opcode and an operand.

The pointer starts at zero and normally advances by two. A taken `jnz`
jump replaces it with the literal operand, which is an absolute index
into the program, not an instruction number. Halt when the pointer moves
past the program.

| Opcode | Instruction | Effect |
|--------|-------------|--------|
| 0 | `adv` | Divide A by a power of two; store in A |
| 1 | `bxl` | XOR B with a literal operand |
| 2 | `bst` | Store the combo operand modulo 8 in B |
| 3 | `jnz` | Jump if A is nonzero |
| 4 | `bxc` | XOR B with C; ignore the operand |
| 5 | `out` | Output the combo operand modulo 8 |
| 6 | `bdv` | Divide A by a power of two; store in B |
| 7 | `cdv` | Divide A by a power of two; store in C |

Combo operands `0` through `3` are constants; `4`, `5`, and `6` read A, B,
and C. Operand `7` is reserved only for combo operands: it is still valid
as a literal or ignored operand. Resolve combo operands only for the
instructions that use them.

The main mathematical techniques are bitwise XOR, modulo 8, and division
by powers of two. Use integer bit shifts instead of floating-point
division or constructing a potentially huge `2 ** exponent`. Preserve
truncation toward zero for negative register values.

Repeated `(pointer, A, B, C)` states prove that execution has entered a
nonhalting cycle, so detect them and report an explicit error. Output does
not affect subsequent execution and is not part of the cycle state.

For `T` executed instructions and `L` outputs, execution takes `O(T + L)`
time and space, assuming constant-time integer operations. Python's
arbitrary-precision integer costs also depend on register bit lengths.
The official example with A = `729` outputs `4,6,3,5,6,3,5,2,1,0`.

## Part 2: reverse execution and base-8 backtracking

Find the smallest positive initial A whose output exactly equals the
program: a self-reproducing program, or quine. Keep the original B and C,
but ignore the original A.

The input program has a useful structure: each loop outputs one value,
divides A by eight, and jumps back to the start while A is nonzero. It
initializes any B and C values it reads within the loop, so no scratch
register state carries over between iterations.

Dividing A by eight removes its lowest octal digit. Thus, after one loop,
the remaining output is the output for the remaining higher octal digits.
This lets us construct A backward, matching progressively longer suffixes
of the desired output:

1. Begin with candidate prefix zero and the last program value.
2. Extend each surviving prefix with every octal digit:
   `candidate = prefix * 8 + digit`.
3. Execute the candidate in the full interpreter with the original B and C.
   Keep it only if its complete output equals the current program suffix.
4. Repeat until the suffix is the entire program, then choose the smallest
   positive surviving candidate.

Keep every matching candidate rather than greedily choosing one, because
a locally valid digit may not extend to a complete solution. The final
comparison checks the full output, including its length, against the full
program.

This is exact backtracking with constraint pruning for the validated loop
structure, not a general-purpose quine solver for arbitrary programs.
The code checks the one-output, divide-by-eight, single-loop, and scratch
register initialization invariants before searching. Unsupported programs
and searches with no solution produce explicit errors.

Work depends on the surviving candidate frontier at each depth, rather
than scanning every integer up to the answer. The worst case is still
exponential, but output-suffix constraints prune this input heavily.
The official Part 2 example gives `117440`.

## Running

Keep personal input in `input.txt` beside `solution.py`. It is ignored by
Git and is not included in the repository.

From the repository root:

```bash
python3 year-2024/day-17/solution.py
python3 year-2024/day-17/solution.py --part 1
python3 year-2024/day-17/solution.py --part 2
```

If already inside `year-2024`:

```bash
python3 day-17/solution.py
python3 day-17/solution.py --part 2
```

Both answers are printed in order by default; `--part` selects just one.
An alternative input path can be supplied as a positional argument.
The default input path is relative to the script, not the working directory.
Invalid input, reserved combo operands, missing operands, and detected
nonhalting cycles produce explicit errors. The solver does not submit answers.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s year-2024/day-17 -v
```

Tests cover the official output, instruction, and quine examples, division
semantics, literal versus combo operands, absolute jumps, preservation of
initial registers during search, no-solution detection, reverse-search
invariants, and invalid or nonhalting programs.
