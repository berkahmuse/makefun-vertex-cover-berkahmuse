"""Minimum vertex cover, exact, for batches of graphs up to 40 vertices.

Approach: a minimum vertex cover is the complement of a maximum
independent set, and a maximum independent set of G is a maximum clique
of the complement graph.  Each connected component is solved apart with
a Tomita-style MCQ branch and bound over bitmasks: greedy colouring of
the candidate set gives the upper bound (a colour class of the
complement is a clique of G, so the colour count bounds any independent
set inside the candidates), and a greedy clique seeds the lower bound.
Vertices are branched on in reverse colour order, which prunes a whole
suffix as soon as its colour bound cannot beat the incumbent.

Complexity: worst case exponential in the component size k (exact
NP-hard problem), but each node costs O(k) bitmask operations and the
colour bound prunes hard in practice for k <= 40; memory is O(k).
"""
import os
import sys

sys.setrecursionlimit(10000)


def alpha_component(k, adj):
    """Size of a maximum independent set of one connected component.

    adj[v] is the neighbour bitmask of v inside the component (k <= 40).
    Works on the complement graph, where the answer is a max clique.
    """
    if k <= 1:
        return k  # empty component: 0; single vertex: independent set 1
    full = (1 << k) - 1
    cadj = [full & ~adj[v] & ~(1 << v) for v in range(k)]

    # Lower bound: greedy clique by descending complement degree,
    # then a plain scan in that order; keep the better of the two.
    best = 0
    cand = full
    c = 0
    while cand:
        m = cand
        bv = -1
        bd = -1
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            d = (cadj[v] & cand).bit_count()
            if d > bd:
                bd = d
                bv = v
        c += 1
        cand &= cadj[bv]
    best = c
    cand = full
    c = 0
    # Complement degrees computed once (k <= 40) instead of per sort key.
    cdeg = [mask.bit_count() for mask in cadj]
    for v in sorted(range(k), key=cdeg.__getitem__, reverse=True):
        if cand >> v & 1:
            c += 1
            cand &= cadj[v]
    if c > best:
        best = c
    best = [best]

    def expand(cand, cur):
        # Greedy colouring of the complement candidates: verts grouped
        # by colour class, colours non-decreasing along the list.
        verts = []
        colors = []
        color = 0
        p = cand
        while p:
            color += 1
            avail = p
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                verts.append(v)
                colors.append(color)
                p &= ~lsb
                avail &= ~lsb
                avail &= ~cadj[v]
        for i in range(len(verts) - 1, -1, -1):
            if cur + colors[i] <= best[0]:
                return
            v = verts[i]
            new = cand & cadj[v]
            if new:
                expand(new, cur + 1)
            elif cur + 1 > best[0]:
                best[0] = cur + 1
            cand &= ~(1 << v)

    expand(full, 0)
    return best[0]


def cover_size(n, adj):
    """Minimum vertex cover size: n minus max independent set size,
    summed over connected components (isolated vertices count 1 each
    toward the independent set, never toward the cover)."""
    seen = 0
    alpha = 0
    for s in range(n):
        if seen >> s & 1:
            continue
        if not adj[s]:
            seen |= 1 << s
            alpha += 1
            continue
        comp = []
        stack = [s]
        seen |= 1 << s
        while stack:
            v = stack.pop()
            comp.append(v)
            nb = adj[v] & ~seen
            while nb:
                lsb = nb & -nb
                nb ^= lsb
                seen |= lsb
                stack.append(lsb.bit_length() - 1)
        k = len(comp)
        if k == 2:
            alpha += 1
            continue
        pos = {v: i for i, v in enumerate(comp)}
        sub = [0] * k
        deg_sum = 0
        for i, v in enumerate(comp):
            m = adj[v]
            deg_sum += m.bit_count()
            nm = 0
            while m:
                lsb = m & -m
                nm |= 1 << pos[lsb.bit_length() - 1]
                m ^= lsb
            sub[i] = nm
        if deg_sum == k * (k - 1):  # clique: independent set is one vertex
            alpha += 1
        else:
            alpha += alpha_component(k, sub)
    return n - alpha


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    if name is None:
        name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))
    if not data:  # empty input file: no graphs, write an empty output
        os.makedirs(out_dir, exist_ok=True)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        open(os.path.join(out_dir, out_name), "w").close()
        return
    idx = 1
    answers = []
    for _ in range(data[0]):
        n = data[idx]
        m = data[idx + 1]
        idx += 2
        adj = [0] * n
        for _ in range(m):
            u = data[idx]
            v = data[idx + 1]
            idx += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(cover_size(n, adj)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
