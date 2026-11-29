# 2024 Day 14: Restroom Redoubt

[Puzzle](https://adventofcode.com/2024/day/14). The solution uses Python 3.9+
and only the standard library.

## Techniques

### Part 1: modular arithmetic

Each robot moves at a constant velocity on a grid whose edges wrap around.
Compute its position directly at time `t`:

```text
x(t) = (x0 + vx * t) % width
y(t) = (y0 + vy * t) % height
```

Python's modulo operator also handles negative velocities correctly.
At `t = 100`, count robots in each quadrant, excluding robots on either
middle axis, then multiply the four counts. Robots sharing a tile still
count separately.

### Part 2: periodicity, exhaustive search, and pattern detection

Integer velocities mean every robot returns to its starting position after
`lcm(width, height)` seconds, although some robots have shorter periods.
For the `101 x 103` grid, searching times `0` through `10402` therefore covers
every possible configuration.

For each frame, put occupied coordinates in a set and count horizontal and
vertical neighboring tile pairs. Check only right and down neighbors so
each pair is counted once. Keep the highest-scoring frame; on ties, keep
the earliest time.

This adjacency score is a heuristic for detecting a structured image,
not a general mathematical test for a Christmas tree. For the input used
here, its unique maximum at `7412` seconds produced a tree, verified by
rendering the frame.

For `R` robots and period `P`, Part 1 takes `O(R)` time and the Part 2 search
takes expected `O(R * P)` time with `O(R)` additional space.

## Running

Keep your personal puzzle input in `input.txt` beside `solution.py`.
The input is ignored by Git and is not included in the repository.

From the repository root:

```bash
python3 year-2024/day-14/solution.py
python3 year-2024/day-14/solution.py --render
```

If already inside `year-2024`, use:

```bash
python3 day-14/solution.py --render
```

The input path defaults to the file beside the script, independently of
the working directory. You can also supply a different input path and
override `--width`, `--height`, or the Part 1 time with `--seconds`.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s year-2024/day-14 -v
```

The eight tests cover the official example (safety factor `12` on an
`11 x 7` grid), wrapping, overlapping robots, middle-axis exclusion,
empty quadrants, full-period search, earliest ties, rendering, and invalid input.
