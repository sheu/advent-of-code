# 2024 Day 23: LAN Party

[Puzzle](https://adventofcode.com/2024/day/23). Python 3.9+, standard library only.

## Techniques

Represent the undirected graph as adjacency sets. Intersect the neighbor
sets of each connected pair to find third vertices of triangles. Require
ordered names `a < b < c` so each triangle is counted exactly once, and
retain triangles containing at least one name starting with `t`.
Duplicate or reversed input edges do not duplicate connections.
The official Part 1 example gives `7`.

Part 2 finds a maximum clique using Bron-Kerbosch backtracking with a
pivot. Intersect candidates with each chosen vertex's neighbors, track
excluded vertices to avoid duplicate maximal cliques, and prune branches
that cannot beat the best size. This is exact, unlike picking high-degree
vertices greedily. Worst-case runtime is exponential. Sort the largest
clique's names for the password; ties use a deterministic lexical choice.
The official password is `co,de,ka,ta`.

## Running and tests

```bash
python3 year-2024/day-23/solution.py
python3 year-2024/day-23/solution.py --part 2
python3 -m unittest discover -s year-2024/day-23 -v
```

From `year-2024`, use `python3 day-23/solution.py`. Input defaults to the
Git-ignored `input.txt` beside the script; an alternative path is supported.
Invalid connections produce explicit errors. The solver does not submit.
