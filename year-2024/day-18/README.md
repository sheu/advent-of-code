# 2024 Day 18: RAM Run

[Puzzle](https://adventofcode.com/2024/day/18). The solution uses Python 3.9+
and only the standard library.

## Part 1: breadth-first search on an unweighted grid

Treat every safe grid cell as a graph vertex. Two vertices are connected
when their cells share a horizontal or vertical edge. Every move costs one
step, so breadth-first search (BFS) finds the shortest route.

Read the falling coordinates in order and mark exactly the first `1024`
bytes as blocked. Preserve duplicate coordinates in the input sequence:
two bytes landing on the same cell still count as two falling bytes, even
though that cell only appears once in the blocked set.

Start BFS at `(0, 0)` and use a FIFO queue (`collections.deque`) to visit
cells in increasing distance. For each cell, inspect its four neighbors,
rejecting out-of-bounds, blocked, or previously visited cells. Mark cells
visited when adding them to the queue so each cell is queued at most once.
The first visit to `(size - 1, size - 1)` gives the shortest distance.

Unlike Day 16, movement has no direction-dependent turn cost, so the state
only needs `(x, y)` and BFS replaces Dijkstra's weighted shortest-path
algorithm. There is no wrapping around grid edges.

A blocked start or exit, or an exhausted search without reaching the exit,
means no route exists. Part 1 reports this as an explicit error.

On an `N x N` grid, BFS takes `O(N^2)` time and space. Input parsing takes
`O(K)` time and space for `K` falling bytes. The official `7 x 7` example
gives `22` steps after the first `12` bytes.

## Part 2: binary search on monotonic reachability

Find the first falling byte that makes the exit unreachable. Reachability
is monotonic: adding corrupted cells can remove routes but cannot create
new ones. Duplicate coordinates may leave reachability unchanged, which
does not break this property.

Use binary search over the number of bytes that have fallen. Keep a lower
bound known to be reachable and an upper bound known to be blocked:

1. The empty grid is reachable; verify that the full byte list blocks it.
2. Test the midpoint prefix by marking its cells corrupted and running BFS.
3. If reachable, move the lower bound up; otherwise, move the upper bound down.
4. When the bounds are consecutive, the upper bound is the first blocked
   prefix length. Return the coordinate at index `length - 1`.

Search the entire input sequence, rather than assuming the first `1024`
bytes are safe. This also handles a byte that immediately corrupts the
start or exit. If the exit remains reachable after every byte, report an
explicit error instead of inventing a blocking coordinate.

Only `O(log K)` BFS checks are needed for `K` bytes, instead of checking
every prefix. Including reconstruction of blocked prefix sets, the search
takes `O((N^2 + K) log K)` time and `O(N^2 + K)` space.
The official example's first blocking byte is `6,1`: a route exists after
20 bytes but not after 21.

## Running

Keep personal input in `input.txt` beside `solution.py`. It is ignored by
Git and is not included in the repository.

From the repository root:

```bash
python3 year-2024/day-18/solution.py
python3 year-2024/day-18/solution.py --part 2
```

If already inside `year-2024`:

```bash
python3 day-18/solution.py
python3 day-18/solution.py --part 2
```

Both answers are printed in order by default; use `--part 1` or `--part 2`
to select one. The defaults are `--size 71 --bytes 1024`; `--bytes` applies
only to Part 1. For the official example input,
use `--size 7 --bytes 12`. An alternative input path can be supplied as a
positional argument; the default path is relative to the script.

Coordinates must lie inside the grid. The byte count must be nonnegative
and cannot exceed the input length. The solver does not submit answers.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s year-2024/day-18 -v
```

Tests cover the official example, empty and single-cell grids, ordered
byte prefixes with repeated coordinates, blocked endpoints, the exact
reachable-to-blocked boundary, first- and last-byte blockers, inputs that
never block the exit, and invalid coordinates, grid sizes, or byte counts.
