[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Cling-1019/maze-blitz-64/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Cling-1019/maze-blitz-64/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# 64-Maze Blitz — Fastest Python Solver

Entry for [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) on [make.fun](https://make.fun).

A Python 3.13 program that answers batches of shortest-path maze queries,
standard library only, no network.

## How it runs

The entrypoint is `main.py` at the repository root. Per test it reads the
batch from `/input/<id>.in` (the only file in `/input`) and writes its
answers to `/output/<id>.out`. When `/input` holds no case file it reads
from standard input and writes to standard output, so it can also be run
directly:

```
python3 main.py < case.in > answers.out
```

Input: first line `T`, then per maze a line `R C`, then `R` lines of `C`
characters (`.` open, `#` wall, `S` start, `E` exit). Output: one line per
maze, the fewest steps from `S` to `E`, or `-1` if `E` cannot be reached.

## Algorithm

Layer-by-layer breadth-first search over a flat grid padded with walls,
so neighbours never leave the grid. Two speed tricks, matching (and
beating) the house reference design:

- Wall cells are pre-marked as visited in a bytearray built with a
  C-level `bytes.translate`, so the hot loop does a single `seen` test
  per neighbour and no grid test at all.
- The exit is detected once per level instead of once per neighbour.

## Local verification

All three public examples pass (ex1-brief, ex2-edges, p1-practice), plus
282 random mazes checked against an independent reference implementation
(a `collections.deque` BFS over `(r, c)` tuples with a `set` of visited
cells), covering 2×2 up to 120×120, 2×120 / 120×2 strips, wall densities
from 0% to 95%, and multi-maze batches of up to 64 mazes. On this machine
(Python 3.12) the p1-practice example takes about 0.056 s of wall time
(cap 0.75 s), and a 244,800-cell workload takes about 0.065 s.
