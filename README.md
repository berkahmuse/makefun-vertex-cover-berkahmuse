# Minimum Vertex Cover — exact MCQ kernel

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
