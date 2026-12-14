# Minimum Vertex Cover — exact MCQ kernel


[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/berkahmuse/makefun-vertex-cover-berkahmuse/rank.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/berkahmuse/makefun-vertex-cover-berkahmuse/reward.svg)](https://make.fun/c/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

Reads a batch of graphs (up to 64 graphs, up to 40 vertices each) from
the single file in `/input` (or `$MAKEFUN_INPUT_DIR`) and writes one
line per graph to `/output` (or `$MAKEFUN_OUTPUT_DIR`): the size of a
minimum vertex cover.

Method: a minimum vertex cover is the complement of a maximum
independent set, which is a maximum clique of the complement graph.
Each connected component is solved exactly with a Tomita-style MCQ
branch and bound over bitmasks — greedy colouring of the complement
candidates bounds the search, a greedy clique seeds the incumbent.
Python 3 standard library only, single file `main.py`.
