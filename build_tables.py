"""Builds tables.txt: three additive (disjoint) pattern databases of 5 tiles each.

Run once before committing: python3 build_tables.py
main.py only reads the result; nothing here runs at solve time.

For each group of 5 tiles a 0-1 breadth-first search runs backwards from the
solved board over states (positions of the 5 tiles, position of the blank).
A move of a group tile costs 1, a move of any other tile costs 0, so the value
kept for a placement of the group (the minimum over blank positions) counts only
the group's own moves. The three groups share no tile, so the sum of the three
values never overshoots the true number of moves (an admissible bound).

A table is dense: index = sum(pos[tile_k] << 4k) over the group's 5 tiles, so
1,048,576 bytes a group (placements that cannot occur hold 0). The three tables
are deflated together and written as base64 text.
"""

import base64
import os
import zlib

GROUPS = ((1, 5, 6, 9, 10), (2, 3, 4, 7, 8), (11, 12, 13, 14, 15))

NEIGHBOURS = []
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
    NEIGHBOURS.append(tuple(_n))


def build_group(tiles):
    size = 1 << 24
    dist = bytearray(b"\xff") * size
    start_p = 0
    for k, t in enumerate(tiles):
        start_p |= (t - 1) << (4 * k)
    start = (start_p << 4) | 15
    dist[start] = 0
    cur = [start]
    d = 0
    shifts = [4 * k for k in range(len(tiles))]
    while cur:
        nxt = []
        i = 0
        d1 = d + 1
        while i < len(cur):
            s = cur[i]
            i += 1
            if dist[s] != d:
                continue
            blank = s & 15
            p = s >> 4
            pos = [(p >> sh) & 15 for sh in shifts]
            for n in NEIGHBOURS[blank]:
                k = -1
                for j in range(5):
                    if pos[j] == n:
                        k = j
                        break
                if k < 0:
                    ns = (p << 4) | n
                    if dist[ns] > d:
                        dist[ns] = d
                        cur.append(ns)
                else:
                    np_ = p + ((blank - n) << shifts[k])
                    ns = (np_ << 4) | n
                    if dist[ns] > d1:
                        dist[ns] = d1
                        nxt.append(ns)
        cur = nxt
        d = d1
    table = bytearray(1 << 20)
    mv = memoryview(dist)
    for p in range(1 << 20):
        m = min(mv[p << 4:(p << 4) + 16])
        if m != 255:
            table[p] = m
    return bytes(table)


def main():
    blob = b"".join(build_group(g) for g in GROUPS)
    packed = base64.b64encode(zlib.compress(blob, 9))
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "tables.txt"), "wb") as f:
        f.write(packed)
        f.write(b"\n")


if __name__ == "__main__":
    main()
