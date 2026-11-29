# 2024 Day 16: Reindeer Maze

[Puzzle](https://adventofcode.com/2024/day/16). The solution uses Python 3.9+
and only the standard library.

## Part 1: Dijkstra's shortest-path algorithm

Model the maze as a weighted graph. Each state includes the reindeer's
position and facing direction:

```text
state = (x, y, facing)
```

The reindeer starts at `S` facing east. Each state has up to three outgoing
actions: move forward onto an open tile for 1 point, or rotate left or right
in place for 1000 points. Turns are allowed even when the tile in front is
a wall, so a dead end can be escaped by making two 90-degree turns.

Facing must be part of the state: reaching the same tile in different
orientations can lead to different future costs. Minimizing the number of
steps alone is not enough because turns are expensive.

Use Dijkstra's algorithm with a min-heap (`heapq`) to explore states in
increasing total score. Keep the best known distance to each state, relax
its outgoing edges, and skip outdated heap entries. The first end state
removed from the heap has the globally lowest score, regardless of its
final facing direction. Continue processing other states at that score to
collect all optimal end orientations for Part 2.

Ordinary breadth-first search is not appropriate because edges have
different costs. All costs are positive, which makes Dijkstra's algorithm
applicable.

For `V` walkable tiles, there are at most `4 * V` states, each with at most
three outgoing edges. The search takes `O(V log V)` time and `O(V)` space.
The two official examples give `7036` and `11048`.

## Part 2: shortest-path predecessor graph and reverse traversal

Find every tile that belongs to at least one minimum-score path, including
`S` and `E`. Extend Dijkstra's algorithm to record all shortest-path
predecessors of each state:

- When a cheaper route is found, replace its predecessor set.
- When an equally cheap route is found, add the extra predecessor.

Do not stop at the first end state: other optimal routes can reach `E`
with different facing directions. Process every state up to the best end
score and collect all end states tied at that score.

Then traverse the predecessor graph backward from all optimal end states
using a stack and a visited set. Project the visited `(x, y, facing)` states
onto distinct `(x, y)` tiles. This counts a tile only once even when several
paths cross it or the reindeer turns in place on it.

Because every action has a positive cost, predecessor distances strictly
decrease during backtracking. The optimal predecessor graph is therefore
acyclic. There is no need to enumerate complete paths, whose number could
be exponential.

Backtracking takes `O(V)` time and space; the overall complexity remains
`O(V log V)` time and `O(V)` space. One search computes both answers.
The official Part 2 examples give `45` and `64`.

## Running

Keep your personal input in `input.txt` beside `solution.py`; it is ignored
by Git and is not included in the repository.

From the repository root:

```bash
python3 year-2024/day-16/solution.py
python3 year-2024/day-16/solution.py --part 2
```

If already inside `year-2024`:

```bash
python3 day-16/solution.py
python3 day-16/solution.py --part 2
```

By default, both answers are printed in order. Use `--part 1` or `--part 2`
to print only the selected answer.
You can supply an alternative input path as a positional argument. The
default input path is relative to the script, not the working directory.
Invalid maps and unreachable end tiles produce explicit errors. The solver
does not submit answers to Advent of Code.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s year-2024/day-16 -v
```

Tests cover both official examples, the initial east-facing direction,
turning around in a dead end, unique tile counting, tied end orientations,
equal-cost routes that merge, unreachable end tiles, and invalid maps.
