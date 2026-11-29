# 2024 Day 20: Race Condition

[Puzzle](https://adventofcode.com/2024/day/20). The solution uses Python 3.9+
and only the standard library.

## Part 1: BFS distance maps and Manhattan-distance shortcuts

Normal movement costs one picosecond per cell, so use breadth-first search
to compute two distance maps:

- The shortest normal distance from `S` to each reachable track tile.
- The shortest normal distance from each track tile to `E`, found by
  running BFS from `E` on the same undirected grid.

The normal race time is the distance from `S` to `E`. During a cheat, walls
do not block movement, so the shortest cheat duration between endpoints is
their Manhattan distance:

```text
cheat_cost = abs(start_x - end_x) + abs(start_y - end_y)
cheated_time = distance_from_S[start] + cheat_cost + distance_to_E[end]
saving = normal_race_time - cheated_time
```

For each possible start tile, enumerate offsets whose Manhattan distance
is between one and two. A valid end must be normal track with a route to
`E`. Count the ordered endpoint pair if its saving is at least `100`.

Cheats are identified by endpoints, not by the route taken through walls.
For example, a diagonal two-step cheat can have two intermediate routes
but counts only once. Enumerating each offset once handles this naturally.
There is no need to enumerate intermediate wall-crossing paths.

Both endpoint distance maps account for the whole race, not just the
local shortcut. The method also works with branches without assuming
every walkable tile lies on one fixed route.

For `V` reachable track tiles and duration limit `R`, counting takes
`O(V * R^2)` time and `O(V + R^2)` additional space. Part 1 uses the constant
limit `R = 2`, making it linear in the track size.

The official example's normal time is `84`. It has `44` cheats saving at
least `2`, `8` saving at least `12`, and `1` saving at least `64`.
None saves at least `100`.

## Part 2: bounded Manhattan-radius endpoint enumeration

The cheat duration increases from at most two picoseconds to at most
twenty. Reuse the same BFS distance maps and saving formula, but enumerate
all nonzero offsets satisfying:

```text
abs(dx) + abs(dy) <= 20
```

This is a diamond-shaped neighborhood containing `840` offsets per start.
For each endpoint, charge its actual Manhattan distance, not the full
twenty picoseconds. Shorter cheats still count, and unused time cannot
be carried into a second cheat.

Each ordered endpoint pair is considered once, regardless of how many
wall-crossing routes connect it. This avoids enumerating exponentially
many movement sequences. The two normal distance maps also ensure that
both the pre-cheat and post-cheat portions of the race are included.

The complexity remains `O(V * R^2)` time and `O(V + R^2)` additional space,
now with `R = 20`. This avoids checking every possible pair of track tiles.
The official example has `285` cheats saving at least `50` picoseconds
and `3` saving at least `76`; none saves at least `100`.

## Running

Keep personal input in `input.txt` beside `solution.py`. It is ignored by
Git and is not included in the repository.

From the repository root:

```bash
python3 year-2024/day-20/solution.py
python3 year-2024/day-20/solution.py --part 2
```

If already inside `year-2024`:

```bash
python3 day-20/solution.py
python3 day-20/solution.py --part 2
```

Both answers are printed in order by default; `--part 1` or `--part 2`
selects one. Use `--min-saving` to change the positive saving threshold,
for example `--min-saving 2` for Part 1 or `--min-saving 50` for Part 2
with the official example input. An alternative input path
can be supplied as a positional argument. The default path is relative
to the script, not the working directory.

Invalid maps, nonpositive limits, and unreachable normal routes produce
explicit errors. The solver does not submit answers.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s year-2024/day-20 -v
```

Tests cover the official race time and cheat counts, diagonal endpoint
deduplication, shorter Part 2 cheats, the inclusive twenty-picosecond
duration boundary, a straight track without useful cheats, unreachable
routes, and invalid maps or limits.
