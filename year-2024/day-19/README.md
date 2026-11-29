# 2024 Day 19: Linen Layout

[Puzzle](https://adventofcode.com/2024/day/19). The solution uses Python 3.9+
and only the standard library.

## Part 1: dynamic programming for string segmentation

This is the classic **word break** problem: can a string be formed by
concatenating entries from a dictionary? Here, the dictionary contains
towel patterns, and each entry can be reused any number of times.

For a design of length `L`, maintain a Boolean array:

```text
reachable[i] = whether the first i stripes can be made from available towels
reachable[0] = true
```

At each reachable index, try every pattern. If the design starts with that
pattern at the index, mark the index immediately after it reachable. The
design is possible if its final index becomes reachable.

This is also reachability in a directed acyclic graph: indices are vertices
and matching patterns form forward edges. Because patterns are nonempty,
every edge moves forward. Iterative dynamic programming avoids recursive
call-stack limits and repeated exploration of the same prefixes.

Do not greedily choose the longest matching towel: a shorter match can be
the only one that leaves a valid remainder. For example, with `wr`, `w`,
and `rr`, the design `wrr` needs `w` followed by `rr`, not `wr` followed
by an unavailable `r`.

Patterns are not reversed. Duplicate pattern entries are deduplicated
because the supply of each pattern is already unlimited.

For one design, `P` patterns, and maximum pattern length `M`, the worst-case
time is `O(L * P * M)` and additional space is `O(L)`. The official example
has `6` possible designs out of `8`.

## Part 2: counting paths with dynamic programming

Replace Boolean reachability with the number of arrangements for each
prefix:

```text
ways[i] = number of towel sequences that form the first i stripes
ways[0] = 1
ways[i + len(pattern)] += ways[i]  # for each matching pattern at i
```

The empty prefix has one arrangement: choosing no towels. At a reachable
index, appending a matching towel extends every arrangement counted there.
Accumulate all matches rather than stopping after the first solution.
The final entry counts every arrangement for that design; zero means the
design is impossible.

This is counting paths through the same acyclic graph of prefix indices.
Increasing indices provide a topological order, so every prefix count is
complete before it is used. Overlapping patterns and repeated uses of the
same pattern are handled without enumerating entire towel sequences.
Duplicate pattern entries are still deduplicated to avoid counting the
same sequence more than once.

Both parts share this counting computation: Part 1 counts designs whose
total is positive, and Part 2 sums the totals across all designs. Python's
arbitrary-precision integers preserve large arrangement counts exactly.

The per-design time remains `O(L * P * M)` with `O(L)` additional entries,
assuming constant-time integer arithmetic; very large counts also incur
big-integer costs. The official example's counts are `2, 1, 4, 6, 0, 1, 2, 0`,
which sum to `16`.

## Running

Keep personal input in `input.txt` beside `solution.py`. It is ignored by
Git and is not included in the repository.

From the repository root:

```bash
python3 year-2024/day-19/solution.py
python3 year-2024/day-19/solution.py --part 2
```

If already inside `year-2024`:

```bash
python3 day-19/solution.py
python3 day-19/solution.py --part 2
```

Both answers are printed in order by default; `--part 1` or `--part 2`
selects one. An alternative input path can be supplied as a positional argument. The
default path is relative to the script, not the working directory.
Patterns and designs must use only `w`, `u`, `b`, `r`, and `g`.
Invalid input produces an explicit error. The solver does not submit answers.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s year-2024/day-19 -v
```

Tests cover the official example, a greedy-choice trap, pattern reuse,
non-reversal, complete matching, overlapping arrangement choices, empty
and impossible remainder counts, duplicate patterns, long designs, and invalid input.
