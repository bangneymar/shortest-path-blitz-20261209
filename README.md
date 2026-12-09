# Fastest Shortest-Path Solver — Dijkstra per Source + Dial's Buckets

[![Shortest Path Blitz: Fastest Solver Wins](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bangneymar/shortest-path-blitz-20261209/rank.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/bangneymar/shortest-path-blitz-20261209/reward.svg)](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/c/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) on make.fun.

## What it does

`main.py` answers single-source shortest-path queries on a large sparse
directed graph with non-negative integer edge weights. It reads one case
from `/input/<id>.in` and writes one exact integer answer per query to
`/output/<id>.out` (`-1` when the target is unreachable, `0` when `s == t`).

## How it is fast

- One Dijkstra run per distinct query source, never one per query, and
  each run stops the moment that source's last target is settled.
- Identical `(s, t)` pairs are answered once and fanned out to every
  repeated query.
- Exact Python integers throughout: path totals pass 2^53 on the hidden
  tests, so no floats anywhere.
- When every edge weight is 0, 1 or 2, Dijkstra runs on a 3-bucket Dial's
  queue (circular buckets, no heap) instead of a binary heap.
- Otherwise a plain binary-heap Dijkstra with minimal per-pop work.
- Input is read as bytes once and parsed with a single C-level split.

## Local results

All 4 public examples pass via the kit's `grade-local` (see below).
On this machine the practice case runs in ~0.13 s wall, and stress tests
against an independent plain Dijkstra agree on every answer over 100+
random cases (zero weights, parallel edges, self-loops, weights to
10^12, unreachable targets, repeated pairs, no-edge graphs).

## Run it

```sh
python3 main.py <input.in> <output.out>
```

With no arguments it reads the only file in `/input` and writes
`/output/<id>.out`, as the grader runs it (Python 3.13, standard
library only, no network).

## License

MIT — see [LICENSE](LICENSE).
