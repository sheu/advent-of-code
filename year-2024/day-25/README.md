# 2024 Day 25: Code Chronicle

[Puzzle](https://adventofcode.com/2024/day/25). Python 3.9+, standard library only.

## Techniques

Compress each seven-by-five schematic into five column heights. Count
filled cells and subtract the fixed base row. Locks extend downward from
the top, while keys extend upward from the bottom; columns must be contiguous.

A lock/key pair fits exactly when every corresponding pair of heights
sums to at most five. Equality is allowed; larger sums mean overlap.
Compare every physical lock with every physical key, preserving distinct
items even if their shapes are identical. This is geometric profile
compression followed by a Cartesian-product compatibility check.

The official example gives `3`. For `L` locks and `K` keys, counting takes
`O(5 * L * K)` time and profile storage takes `O(5 * (L + K))` space.

## Part 2: final delivery

Part 2 has no additional computational puzzle. After collecting the other
49 stars, use the puzzle page's **Deliver The Chronicle** button to finish
the year and receive the 50th star. Both parts are complete for this input;
Part 1's accepted answer is `3671`.

## Running and tests

```bash
python3 year-2024/day-25/solution.py
python3 -m unittest discover -s year-2024/day-25 -v
```

From `year-2024`, use `python3 day-25/solution.py`. The default input is
Git-ignored `input.txt` beside the script. The solver does not submit.
