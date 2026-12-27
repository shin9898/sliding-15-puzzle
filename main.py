"""Sliding 15-puzzle: fewest moves to the solved board, proven by an exact search.

Search: IDA* (iterative deepening A*) with an additive pattern database bound
made of three disjoint 5-tile tables (see build_tables.py). The bound never
overshoots, so the first solution found at the smallest bound is a shortest one.

Input: /input/<id>.in (the only file there) holding 1..14 boards of 4 lines each;
answers go to /output/<id>.out, one number a line. Without /input the boards are
read from standard input and the answers printed (for local checks).
"""

import base64
import os
import sys
import zlib

GROUPS = ((1, 2, 3, 5, 6), (4, 7, 8, 11, 12), (9, 10, 13, 14, 15))
TABLE_SIZE = 1 << 20


def load_tables():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "tables.txt"), "rb") as f:
        blob = zlib.decompress(base64.b64decode(f.read()))
    return (
        blob[:TABLE_SIZE],
        blob[TABLE_SIZE:2 * TABLE_SIZE],
        blob[2 * TABLE_SIZE:3 * TABLE_SIZE],
    )


T0, T1, T2 = load_tables()

# GRP[t]: which table tile t belongs to; MUL[t]: its place value in that index.
GRP = [0] * 16
MUL = [0] * 16
for _g, _tiles in enumerate(GROUPS):
    for _k, _t in enumerate(_tiles):
        GRP[_t] = _g
        MUL[_t] = 1 << (4 * _k)

NB = []
for _p in range(16):
    _r, _c = divmod(_p, 4)
    _n = []
    if _r > 0:
        _n.append(_p - 4)
    if _r < 3:
        _n.append(_p + 4)
    if _c > 0:
        _n.append(_p - 1)
    if _c < 3:
        _n.append(_p + 1)
    NB.append(tuple(_n))
NB = tuple(NB)


def _dfs(B, blank, prev, g, i0, i1, i2, bound,
         NB=NB, GRP=GRP, MUL=MUL, T0=T0, T1=T1, T2=T2):
    """Depth-first search under `bound`; returns the solution length or 0."""
    g1 = g + 1
    for nb in NB[blank]:
        if nb == prev:
            continue
        t = B[nb]
        d = (blank - nb) * MUL[t]
        gi = GRP[t]
        if gi == 0:
            j0 = i0 + d
            j1 = i1
            j2 = i2
        elif gi == 1:
            j0 = i0
            j1 = i1 + d
            j2 = i2
        else:
            j0 = i0
            j1 = i1
            j2 = i2 + d
        h = T0[j0] + T1[j1] + T2[j2]
        if h == 0:
            return g1
        if g1 + h > bound:
            continue
        B[blank] = t
        B[nb] = 0
        r = _dfs(B, nb, blank, g1, j0, j1, j2, bound)
        B[nb] = t
        B[blank] = 0
        if r:
            return r
    return 0


def solve(board):
    """board: 16 tiles, row by row, 0 the blank. Returns the fewest moves."""
    B = list(board)
    i0 = i1 = i2 = 0
    blank = 0
    for p, t in enumerate(B):
        if t == 0:
            blank = p
            continue
        gi = GRP[t]
        if gi == 0:
            i0 += p * MUL[t]
        elif gi == 1:
            i1 += p * MUL[t]
        else:
            i2 += p * MUL[t]
    h = T0[i0] + T1[i1] + T2[i2]
    if h == 0:
        return 0
    # Every table value has the parity of its tiles' Manhattan distance, so the
    # bound and every solution length share one parity: step the bound by 2.
    bound = h
    while True:
        r = _dfs(B, blank, -1, 0, i0, i1, i2, bound)
        if r:
            return r
        bound += 2


def solve_text(text):
    nums = [int(x) for x in text.split()]
    out = []
    for k in range(0, len(nums) - len(nums) % 16, 16):
        out.append(str(solve(nums[k:k + 16])))
    return "\n".join(out) + "\n" if out else ""


def main():
    in_dir = "/input"
    if os.path.isdir(in_dir):
        names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), "r", encoding="utf-8") as f:
                answer = solve_text(f.read())
            out_path = os.path.join("/output", name[:-3] + ".out")
            with open(out_path, "w", encoding="utf-8", newline="\n") as f:
                f.write(answer)
            return
    sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
