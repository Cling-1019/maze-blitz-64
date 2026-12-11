"""64-Maze Blitz entry: shortest path in each maze (BFS), file mode + stdin fallback.

Reads a batch of mazes from /input/<id>.in and writes answers to /output/<id>.out
(stdin/stdout fallback when run outside the grader, e.g. the listing's sample check).
Python 3.13, standard library only.

Speed design (matches the house reference: layer-by-layer BFS over a flat grid
padded with walls, and faster): the wall cells are pre-marked as visited in a
bytearray built with a C-level bytes.translate, so the hot loop does a single
`seen` test per neighbour and no grid test at all; the exit is detected once per
level instead of once per neighbour.
"""

import os
import sys

# bytes.translate table: '#' (35) -> 1 (blocked/visited), everything else -> 0.
_WALL_TABLE = bytes(1 if i == 35 else 0 for i in range(256))


def bfs(rows, R, C):
    """Shortest steps from S to E in one maze, or -1."""
    W = C + 2
    wallrow = b'#' * W
    grid = wallrow + b''.join(b'#' + row + b'#' for row in rows) + wallrow
    s = grid.find(b'S')
    e = grid.find(b'E')
    # Walls are pre-marked visited, so the hot loop tests only `seen`.
    seen = bytearray(grid.translate(_WALL_TABLE))
    seen[s] = 1
    frontier = [s]
    level = 0
    while frontier:
        level += 1
        nxt = []
        append = nxt.append
        for u in frontier:
            v = u - 1
            if not seen[v]:
                seen[v] = 1
                append(v)
            v = u + 1
            if not seen[v]:
                seen[v] = 1
                append(v)
            v = u - W
            if not seen[v]:
                seen[v] = 1
                append(v)
            v = u + W
            if not seen[v]:
                seen[v] = 1
                append(v)
        if seen[e]:
            return level
        frontier = nxt
    return -1


def solve(data):
    toks = data.split()
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        R = int(toks[idx])
        C = int(toks[idx + 1])
        idx += 2
        out.append(str(bfs(toks[idx:idx + R], R, C)))
        idx += R
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = "/input"
    out_dir = "/output"
    if os.path.isdir(in_dir):
        names = os.listdir(in_dir)
        if names:
            in_path = os.path.join(in_dir, names[0])
            with open(in_path, "rb") as f:
                data = f.read()
            result = solve(data)
            os.makedirs(out_dir, exist_ok=True)
            base = os.path.splitext(names[0])[0]
            with open(os.path.join(out_dir, base + ".out"), "wb") as f:
                f.write(result)
            return
    data = sys.stdin.buffer.read()
    sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
