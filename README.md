# u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Siksuk72/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Siksuk72/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast Python 3.13 Dijkstra solver for the "Shortest Path Blitz: Fastest Solver Wins" bounty: it groups queries by source, runs Dijkstra (binary heap) once per distinct source, and stops early as soon as every target asked from that source is settled. It reads one case from `/input/<id>.in` and writes one exact integer answer per query to `/output/<id>.out` — the minimum total weight of a directed path from `s` to `t`, or `-1` when unreachable (`0` when `s == t`). Built on a flat CSR adjacency, fast whole-file byte parsing, and exact integer arithmetic (answers can exceed 2**53), with short-circuits for the no-edge case, sources with no outgoing edge, and `s == t` queries.

## Run it

```sh
# /input/<id>.in is mounted read-only; the answer lands in /output/<id>.out
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=hz26ha21&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
