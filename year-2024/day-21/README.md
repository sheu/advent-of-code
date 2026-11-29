# 2024 Day 21: Keypad Conundrum

[Puzzle](https://adventofcode.com/2024/day/21). Python 3.9+, standard library only.

## Techniques

Use memoized dynamic programming over keypad transitions and robot depth.
Each transition starts the controlling keypad at `A`, moves the controlled
arm to its target, and activates it. Activation leaves the controller at
`A`, so successive target-key transitions can be optimized independently.

At each level, Dijkstra's algorithm searches states containing both the
controlled key and the previous controller key. Moving along an arrow
costs the recursively computed transition on the next directional keypad.
At the human level, each arrow or activation costs one press.

Only actual keypad coordinates are traversable, so gaps are never entered.
Unlike selecting one geometric route greedily, the weighted search
considers every possible route and minimizes the complete nested cost.
Caching `(keypad, start, target, depth)` avoids expanding exponentially
long button strings.

Part 1 uses two directional robot keypads. Multiply each minimal code
length by its numeric prefix, ignoring leading zeroes, and sum. The
official example totals `126384`.

Part 2 uses the identical recurrence with 25 directional robot keypads.
Only transition costs are stored, not the enormous expanded button
sequences. The five example codes total `154115708116294` at this depth.
All arithmetic uses exact Python integers.

Keypads have fixed size, so the cached transition work grows linearly
with depth; processing codes is linear in their total character count.
Big-integer arithmetic costs also grow with the resulting counts.

## Running and tests

From the repository root:

```bash
python3 year-2024/day-21/solution.py
python3 year-2024/day-21/solution.py --part 2
python3 -m unittest discover -s year-2024/day-21 -v
```

From `year-2024`, use `python3 day-21/solution.py`. The default input is
`input.txt` beside the script and is Git-ignored. An alternative path can
be supplied. The solver itself does not submit answers.
