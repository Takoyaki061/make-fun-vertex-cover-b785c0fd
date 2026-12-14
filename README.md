# Minimum Vertex Cover — fast exact solver

[![make.fun · u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Takoyaki061/make-fun-vertex-cover-b785c0fd/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/Takoyaki061/make-fun-vertex-cover-b785c0fd/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c5cff)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Exact minimum vertex cover sizes for batches of up to 64 graphs of up to 40
vertices, in pure Python 3.13 (standard library only).

## How it works

Minimum vertex cover = `N` − maximum independent set, and a maximum
independent set is a maximum clique of the complement graph. `main.py`
solves that with a bitset branch-and-bound (BBMC style):

- adjacency as Python integer bitmasks, complement adjacency precomputed;
- greedy colouring of the complement at each node gives the bound (each
  colour class is a clique of the original graph, so an independent set
  takes at most one vertex per colour);
- degree-0/1 reduction first: a leaf can always be taken into some maximum
  independent set, removing it and its neighbour (this collapses trees and
  forests outright);
- sparse graphs are relabelled by ascending degree so the colouring order
  is degree-ordered at every node, and disconnected parts are solved
  separately;
- a dynamic minimum-degree greedy independent set seeds the lower bound.

It reads the batch from the single `.in` file in `$MAKEFUN_INPUT_DIR`
(falling back to `/input`) and writes one answer per graph to the matching
`.out` file in `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

## Run it

```sh
MAKEFUN_INPUT_DIR=input MAKEFUN_OUTPUT_DIR=output python3.13 -P -s main.py
```

Built for the [make.fun minimum vertex cover bounty](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd).
