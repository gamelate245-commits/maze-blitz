# 64-Maze Blitz: Fastest Python Solver Wins — make.fun program/v1 entry.
# main.py (Python 3.13, standard library only).
# Reads a batch of grid mazes from /input/<id>.in (the only file in /input)
# and writes one line per maze to /output/<id>.out: the minimum number of
# 4-directional steps from 'S' to 'E', or -1 if unreachable.
# For local testing: python3 main.py <input.in> <output.out>
#
# Algorithm: bidirectional breadth-first search over a flat wall-padded
# grid. Both searches expand one whole layer at a time, always expanding
# the smaller frontier. A generated cell already reached from the other
# side gives a candidate ds + 1 + dt (or dt + 1 + ds); the minimum
# candidate of the first layer that meets is the exact shortest-path
# length, so the search returns it at once. Distances double as visited
# marks (a list holds -1 until a side reaches the cell), neighbours are
# unrolled, and the grid is one flat bytes object padded with walls so no
# bounds checks are needed.

import os
import sys

WALL = 35  # ord('#')


def shortest(grid, w, s, e):
    n = len(grid)
    ds = [-1] * n  # distance from S, -1 = unreached by S
    dt = [-1] * n  # distance from E, -1 = unreached by E
    ds[s] = 0
    dt[e] = 0
    front_s = [s]
    front_t = [e]
    depth_s = 0
    depth_t = 0
    best = None
    while front_s and front_t:
        if len(front_s) <= len(front_t):
            # Expand one S layer.
            nxt = []
            append = nxt.append
            d = depth_s
            nd = d + 1
            for i in front_s:
                j = i - 1
                if grid[j] != WALL and ds[j] < 0:
                    t = dt[j]
                    if t >= 0:
                        cand = nd + t
                        if best is None or cand < best:
                            best = cand
                    else:
                        ds[j] = nd
                        append(j)
                j = i + 1
                if grid[j] != WALL and ds[j] < 0:
                    t = dt[j]
                    if t >= 0:
                        cand = nd + t
                        if best is None or cand < best:
                            best = cand
                    else:
                        ds[j] = nd
                        append(j)
                j = i - w
                if grid[j] != WALL and ds[j] < 0:
                    t = dt[j]
                    if t >= 0:
                        cand = nd + t
                        if best is None or cand < best:
                            best = cand
                    else:
                        ds[j] = nd
                        append(j)
                j = i + w
                if grid[j] != WALL and ds[j] < 0:
                    t = dt[j]
                    if t >= 0:
                        cand = nd + t
                        if best is None or cand < best:
                            best = cand
                    else:
                        ds[j] = nd
                        append(j)
            if best is not None:
                return best
            front_s = nxt
            depth_s = nd
        else:
            # Expand one E layer.
            nxt = []
            append = nxt.append
            d = depth_t
            nd = d + 1
            for i in front_t:
                j = i - 1
                if grid[j] != WALL and dt[j] < 0:
                    t = ds[j]
                    if t >= 0:
                        cand = nd + t
                        if best is None or cand < best:
                            best = cand
                    else:
                        dt[j] = nd
                        append(j)
                j = i + 1
                if grid[j] != WALL and dt[j] < 0:
                    t = ds[j]
                    if t >= 0:
                        cand = nd + t
                        if best is None or cand < best:
                            best = cand
                    else:
                        dt[j] = nd
                        append(j)
                j = i - w
                if grid[j] != WALL and dt[j] < 0:
                    t = ds[j]
                    if t >= 0:
                        cand = nd + t
                        if best is None or cand < best:
                            best = cand
                    else:
                        dt[j] = nd
                        append(j)
                j = i + w
                if grid[j] != WALL and dt[j] < 0:
                    t = ds[j]
                    if t >= 0:
                        cand = nd + t
                        if best is None or cand < best:
                            best = cand
                    else:
                        dt[j] = nd
                        append(j)
            if best is not None:
                return best
            front_t = nxt
            depth_t = nd
    return -1 if best is None else best


def solve(data):
    toks = data.split()
    t = int(toks[0])
    idx = 1
    out = []
    for _ in range(t):
        r = int(toks[idx])
        c = int(toks[idx + 1])
        idx += 2
        rows = toks[idx:idx + r]
        idx += r
        w = c + 2
        pad = b'#' * w
        grid = pad + b''.join(b'#' + row + b'#' for row in rows) + pad
        s = grid.find(b'S')
        e = grid.find(b'E')
        out.append(str(shortest(grid, w, s, e)))
    return '\n'.join(out) + '\n'


def main():
    if len(sys.argv) > 1:
        in_path = sys.argv[1]
        out_path = sys.argv[2] if len(sys.argv) > 2 else None
    else:
        names = sorted(n for n in os.listdir('/input') if n.endswith('.in'))
        in_path = '/input/' + names[0]
        out_path = '/output/' + names[0][:-3] + '.out'
    with open(in_path, 'rb') as f:
        data = f.read()
    result = solve(data)
    if out_path is None:
        sys.stdout.write(result)
    else:
        d = os.path.dirname(out_path)
        if d:
            os.makedirs(d, exist_ok=True)
        with open(out_path, 'w') as f:
            f.write(result)


if __name__ == '__main__':
    main()
