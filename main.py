"""Exact minimum vertex cover for batches of graphs with at most 40 vertices.

Minimum vertex cover = N - (maximum independent set).  The maximum
independent set is found as a maximum clique of the complement graph with a
bitset branch-and-bound (BBMC style): greedy colouring of the complement
gives the bound, vertices are branched on from the highest colour down.
Before the search, degree-0/1 reductions take leaves into the independent
set, disconnected parts are solved separately, sparse graphs are relabelled
by ascending degree (which makes the colouring order much stronger), and a
dynamic minimum-degree greedy independent set seeds the lower bound.
Standard library only.
"""
import os

BIT = [1 << i for i in range(40)]


def alpha(n, adj):
    """Size of a maximum independent set of the graph (n, adj bitmasks)."""
    if n == 0:
        return 0
    deg = [a.bit_count() for a in adj]
    m2 = sum(deg)
    if m2 == 0:
        return n
    full = (1 << n) - 1

    # Relabel sparse, non-regular graphs by ascending degree: the colouring
    # below picks the lowest-numbered vertex first, so this orders it by
    # degree for free at every search node.
    if m2 <= 520 and min(deg) < max(deg):
        order = sorted(range(n), key=deg.__getitem__)
        pos = [0] * n
        for i, v in enumerate(order):
            pos[v] = i
        new = [0] * n
        for i, v in enumerate(order):
            q = adj[v]
            mask = 0
            while q:
                b = q & -q
                mask |= BIT[pos[b.bit_length() - 1]]
                q ^= b
            new[i] = mask
        adj = new
        deg = [deg[v] for v in order]

    # Degree-0/1 reduction: a leaf (or isolated vertex) can always be taken
    # into some maximum independent set, removing it and its neighbour.
    base = 0
    alive = full
    if min(deg) <= 1:
        d = deg[:]
        stack = [v for v in range(n) if d[v] <= 1]
        removed = 0
        while stack:
            v = stack.pop()
            if removed >> v & 1 or d[v] > 1:
                continue
            base += 1
            # remove v, then its one remaining neighbour if it has one
            targets = adj[v] & ~removed
            targets |= BIT[v]
            while targets:
                b = targets & -targets
                x = b.bit_length() - 1
                targets ^= b
                if removed >> x & 1:
                    continue
                removed |= b
                q = adj[x] & ~removed
                while q:
                    bb = q & -q
                    w = bb.bit_length() - 1
                    q ^= bb
                    d[w] -= 1
                    if d[w] <= 1:
                        stack.append(w)
        alive = full & ~removed
        if not alive:
            return base

    adj_c = [full & ~adj[v] & ~BIT[v] for v in range(n)]
    # Complement adjacency plus the vertex itself: one mask clears a vertex
    # and everything that cannot share its colour class.
    adj_cs = [adj_c[v] | BIT[v] for v in range(n)]

    # Split into connected components when the graph is sparse enough that
    # this is likely to pay; each part is solved on its own.
    parts = [alive]
    if m2 <= 10 * n:
        parts = []
        rest = alive
        while rest:
            comp = rest & -rest
            frontier = comp
            while frontier:
                nb = 0
                q = frontier
                while q:
                    b = q & -q
                    nb |= adj[b.bit_length() - 1]
                    q ^= b
                frontier = nb & rest & ~comp
                comp |= frontier
            parts.append(comp)
            rest &= ~comp

    total = base
    for part in parts:
        # Dynamic minimum-degree greedy independent set: lower bound.
        q_all = part
        best = 0
        while q_all:
            q = q_all
            bv = -1
            bd = 99
            while q:
                b = q & -q
                v = b.bit_length() - 1
                q ^= b
                dg = (adj[v] & q_all).bit_count()
                if dg < bd:
                    bd = dg
                    bv = v
            best += 1
            q_all &= ~(adj[bv] | BIT[bv])
        best_box = [best]

        def expand(cand, cur, adj_c=adj_c, adj_cs=adj_cs, best_box=best_box):
            # Greedy colouring of the complement graph restricted to cand:
            # each colour class is a clique of the original graph, so the
            # number of colours bounds any independent set inside cand.
            verts = []
            colors = []
            color = 0
            uncolored = cand
            while uncolored:
                color += 1
                avail = uncolored
                while avail:
                    b = avail & -avail
                    v = b.bit_length() - 1
                    verts.append(v)
                    colors.append(color)
                    uncolored &= ~b
                    avail &= ~adj_cs[v]
            best = best_box[0]
            while verts:
                if cur + colors.pop() <= best:
                    return
                v = verts.pop()
                new_cand = cand & adj_c[v]
                if new_cand:
                    expand(new_cand, cur + 1)
                    best = best_box[0]
                elif cur + 1 > best:
                    best = cur + 1
                    best_box[0] = best
                cand &= ~BIT[v]

        expand(part, 0)
        total += best_box[0]
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = [f for f in os.listdir(in_dir) if f.endswith(".in")][0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = list(map(int, fh.read().split()))
    out = []
    i = 1
    for _ in range(data[0]):
        n = data[i]
        m = data[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u = data[i]
            v = data[i + 1]
            i += 2
            adj[u] |= BIT[v]
            adj[v] |= BIT[u]
        out.append(str(n - alpha(n, adj)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
        fh.write("\n".join(out) + "\n")


main()
