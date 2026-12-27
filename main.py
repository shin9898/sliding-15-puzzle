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

GROUPS = ((1, 5, 6, 9, 10), (2, 3, 4, 7, 8), (11, 12, 13, 14, 15))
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

# Mirror across the main diagonal: the solved board maps to itself, so the
# fewest moves of a board equal those of its mirror, and the tables read on the
# mirror give a second admissible bound. TR[p]: mirrored cell; tile t becomes
# the tile whose home is TR[home of t].
TR = tuple((p % 4) * 4 + p // 4 for p in range(16))
MGRP = [0] * 16
MMUL = [0] * 16
for _t in range(1, 16):
    _m = TR[_t - 1] + 1
    MGRP[_t] = GRP[_m]
    MMUL[_t] = MUL[_m]

# MOVES[blank << 4 | prev]: (cell, delta on the board, delta on the mirror) for
# each tile that may slide into the blank, leaving out the move straight back.
# The root uses prev == blank, which excludes nothing.
MOVES = [()] * 256
for _b in range(16):
    for _q in range(16):
        MOVES[_b << 4 | _q] = tuple(
            (_n, _b - _n, TR[_b] - TR[_n]) for _n in NB[_b] if _n != _q)
MOVES = tuple(MOVES)


def _dfs(B, blank, prev, g, i0, i1, i2, k0, k1, k2, bound,
         MOVES=MOVES, GRP=GRP, MUL=MUL, MGRP=MGRP, MMUL=MMUL,
         T0=T0, T1=T1, T2=T2):
    """Depth-first search under `bound`; returns the solution length or 0.

    i0..i2 index the tables for the board, k0..k2 for its mirror.
    """
    g1 = g + 1
    rb = bound - g1
    for nb, dp, dm in MOVES[blank << 4 | prev]:
        t = B[nb]
        d = dp * MUL[t]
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
        if h > rb:
            continue
        d = dm * MMUL[t]
        gi = MGRP[t]
        if gi == 0:
            m0 = k0 + d
            m1 = k1
            m2 = k2
        elif gi == 1:
            m0 = k0
            m1 = k1 + d
            m2 = k2
        else:
            m0 = k0
            m1 = k1
            m2 = k2 + d
        if T0[m0] + T1[m1] + T2[m2] > rb:
            continue
        B[blank] = t
        B[nb] = 0
        r = _dfs(B, nb, blank, g1, j0, j1, j2, m0, m1, m2, bound)
        B[nb] = t
        B[blank] = 0
        if r:
            return r
    return 0


def solve(board):
    """board: 16 tiles, row by row, 0 the blank. Returns the fewest moves."""
    B = list(board)
    idx = [0, 0, 0]
    midx = [0, 0, 0]
    blank = 0
    for p, t in enumerate(B):
        if t == 0:
            blank = p
            continue
        idx[GRP[t]] += p * MUL[t]
        midx[MGRP[t]] += TR[p] * MMUL[t]
    i0, i1, i2 = idx
    k0, k1, k2 = midx
    h = T0[i0] + T1[i1] + T2[i2]
    if h == 0:
        return 0
    h = max(h, T0[k0] + T1[k1] + T2[k2])
    # Every table value has the parity of its tiles' Manhattan distance, so the
    # bound and every solution length share one parity: step the bound by 2.
    bound = h
    while True:
        r = _dfs(B, blank, blank, 0, i0, i1, i2, k0, k1, k2, bound)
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
