# 2024 Day 15: Warehouse Woes

[Puzzle](https://adventofcode.com/2024/day/15). The solution uses Python 3.9+
and only the standard library.

## Techniques

### Part 1: grid simulation and chain pushing

Simulate the robot's moves in order. Store walls and box coordinates in sets
for expected constant-time collision checks. The robot moves one grid cell
at a time; when it encounters a box, it must also push every box ahead of it.
If any required destination is a wall, the entire move is cancelled.

After all moves, sum the boxes' GPS coordinates:

```text
GPS = 100 * y + x
```

Coordinates are measured from the map's top-left corner, not from an
interior wall. The official examples give `2028` and `10092`.

### Part 2: dependency graph traversal and atomic updates

Expand the original map horizontally: walls become `##`, boxes become `[]`,
floor becomes `..`, and the robot becomes `@.`. The movement sequence and
the robot's one-cell step size stay unchanged.

Represent each box by its left coordinate and a width of two. Collision
lookup recognizes either half as the same box. Horizontal pushes still
form chains, but vertical pushes can branch: one box can depend on two
other boxes moving, and different branches can depend on a shared box.

Treat this as an implicit dependency graph. Before changing anything, use
an iterative depth-first search with a stack and a visited set to collect
every box that must move. Check the destination of both halves of each
box. Ignore dependencies on already visited boxes, including a box's
overlap with itself during a horizontal move.

If any destination is a wall, leave the robot and every box unchanged.
Otherwise, remove all affected old box coordinates and then insert all
translated coordinates. This two-phase update makes the move atomic and
avoids overwriting boxes whose old cells are another box's destination.
Finally, move the robot.

The same algorithm handles Part 1 using box width one. For Part 2, GPS
coordinates use the box's left edge. The official large example gives
`9021`. Unlike Day 14's tree detection, this is an exact simulation, not
a heuristic or a shortest-path search.

For `M` moves and `B` boxes, simulation takes expected
`O(M * (B + 1))` time in the worst case. Most moves examine only a small
number of boxes. Push planning uses at most `O(B)` additional space;
the warehouse itself stores its walls and boxes in sets.

## Running

Keep your personal puzzle input in `input.txt` beside `solution.py`.
It is ignored by Git and is not included in the repository.

From the repository root:

```bash
python3 year-2024/day-15/solution.py
python3 year-2024/day-15/solution.py --render
python3 year-2024/day-15/solution.py --part 1
python3 year-2024/day-15/solution.py --part 2 --render
```

If already inside `year-2024`, use:

```bash
python3 day-15/solution.py
python3 day-15/solution.py --render
```

By default, both parts run in order, each starting from the original input.
You can supply an alternative input path as a positional argument.
The default input path is relative to the script, not the working directory.
The solver does not submit answers to Advent of Code.

Use `--render` to draw the final map after each selected part's answer.
Walls are `#`, empty floor is `.`, the robot is `@`, and boxes are `O`
in Part 1 or `[]` in Part 2. Rendering uses the final simulated state without
running the moves again.

## Graphical playback

`visualize.py` opens a 2D window showing the original warehouse before any
moves. It uses Python's standard-library Tkinter toolkit, which requires
Python with Tk support and a graphical desktop session.

From the repository root:

```bash
python3 year-2024/day-15/visualize.py
python3 year-2024/day-15/visualize.py --part 2
```

If already inside `year-2024`, use:

```bash
python3 day-15/visualize.py --part 2
```

Press **Play** to animate every move from start to finish. Use **Pause**,
**Step**, or **Restart** to inspect the simulation, and adjust the speed
slider between 1 and 500 moves per second. Actual speed depends on rendering
performance. The part selector switches between warehouses and resets
playback to the start. Pressing Play after completion replays from the start.

Walls are gray, boxes are gold, and the robot is cyan. Part 2 boxes are drawn
two cells wide. A move counter, progress bar, and current GPS total show
progress, including attempted moves blocked by walls.

The viewer calls the same `Warehouse.move` implementation as the solver.
Tkinter's event loop schedules one move at a time without blocking the
controls. Canvas objects are reused, and only boxes whose positions change
are repositioned; the full move history is not stored.

## Tests

From the repository root:

```bash
python3 -m unittest discover -s year-2024/day-15 -v
```

Tests cover the official examples, blocked chains, horizontal pushes from
either half of a wide box, upward and downward branching pushes with
shared dependencies, atomic cancellation when one branch hits a wall,
invalid input, and rendered maps matching both official final layouts.
Graphical tests exercise canvas updates, play/pause, completion, restart,
and part switching; they require Tkinter and a desktop session.

To run only the solver tests without a graphical session:

```bash
python3 -m unittest discover -s year-2024/day-15 -p test_solution.py -v
```
