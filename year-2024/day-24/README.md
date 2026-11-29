# 2024 Day 24: Crossed Wires

[Puzzle](https://adventofcode.com/2024/day/24). Python 3.9+, standard library only.

## Techniques

Part 1 is dependency-graph evaluation of a Boolean circuit. Recursively
evaluate each gate's inputs and memoize wire values so shared subcircuits
are calculated once. An active recursion set detects cycles, and undefined
wires and duplicate drivers produce explicit errors.

Use bitwise AND, OR, and XOR on the input bits. Assemble the output as
`sum(z_bit << bit_index)` with `z00` the least significant bit. The official
examples give `4` and `2024`. Evaluation takes linear time and space in
the circuit's wires and gates.

Part 2 uses structural constraint solving with bounded backtracking.
Recognize a complete ripple-carry adder: each bit computes propagate
`x XOR y`, generate `x AND y`, sum `propagate XOR carry`, and next carry
`generate OR (propagate AND carry)`. Bit zero and the final carry are
handled separately.

Walk the adder from its least significant bit. At the first structural
mismatch, propose output swaps from compatible gate-input pairs; prefer
pairs sharing an already expected input. Backtrack over exactly four
disjoint swaps, memoizing previously tried swap sets. Gates' input wires
are never rewritten. The final circuit must match the entire adder,
not merely produce the right result for the supplied input.

The ripple-carry identities prove correct addition for every input by
induction over the bits. A synthetic four-bit repair is also tested
exhaustively across all 256 input pairs. This solver explicitly supports
the puzzle's canonical ripple-carry structure, not arbitrary equivalent
adder circuits; unsupported structures or unrepairable circuits error.
Repair search is combinatorial, with only four swapped pairs allowed.

## Running and tests

```bash
python3 year-2024/day-24/solution.py
python3 year-2024/day-24/solution.py --part 2
python3 -m unittest discover -s year-2024/day-24 -v
```

From `year-2024`, use `python3 day-24/solution.py`. The default `input.txt`
is Git-ignored and lives beside the script. The solver does not submit.
