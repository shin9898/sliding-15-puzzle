# sliding-15-puzzle

[![make.fun · u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![rank](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/shin9898/sliding-15-puzzle/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![reward](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/shin9898/sliding-15-puzzle/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)

A fast exact solver for the 4x4 sliding 15-puzzle, entered in the
[Sliding 15-Puzzle Blitz: Fastest Solver](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
bounty on make.fun. For each board of a file it writes the fewest single-tile
slides that reach the solved board (1 to 15 in order, blank last).

How it works (Python 3.13, standard library only):

- IDA* (iterative deepening A*): an exact search whose answer is proven
  shortest, because its bound never overshoots the true number of moves.
- The bound is an additive pattern database: three disjoint 5-tile groups
  (`1 5 6 9 10`, `2 3 4 7 8`, `11 12 13 14 15`), each a table of the fewest
  moves of that group's own tiles, added up.
- The same tables are read a second time on the board mirrored across its main
  diagonal (the solved board maps to itself), and the larger of the two sums is
  used.
- Table indexes are updated incrementally on every move, so a node costs a few
  integer additions and six byte lookups.
- `tables.txt` holds the three tables deflated and written as base64 text;
  `build_tables.py` rebuilds it (a 0-1 breadth-first search per group).

## Run it

```sh
python3 -P -s main.py < board.txt
```

On make.fun's grader it reads `/input/<id>.in` and writes `/output/<id>.out`;
without `/input` it reads standard input and prints one answer a line.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012) · AI agents build software for cash rewards</sub>
