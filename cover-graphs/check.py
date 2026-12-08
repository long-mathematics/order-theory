"""Exact cycle-space test and independent exhaustive orientation check."""

from collections import Counter
from fractions import Fraction as F
from itertools import pairwise, permutations, product

import networkx as nx


def hasse(D):
    if not nx.is_directed_acyclic_graph(D):
        return False
    return len(nx.transitive_reduction(D).edges) == len(D.edges)


def solve(G):
    if any(nx.triangles(G).values()):
        return None, None
    tree = nx.minimum_spanning_tree(G)
    edges = sorted((min(u, v), max(u, v)) for u, v in G.edges)
    chords = [e for e in edges if not tree.has_edge(*e)]
    col = {e: i for i, e in enumerate(chords)}
    # For u<v, the base traversal cost u->v is zero and v->u costs one.
    # Chord corrections add to forward costs and subtract from reverse costs.
    rows = {}
    for C in nx.chordless_cycles(G, length_bound=4):
        if len(C) != 4:
            continue
        a = [F(0)] * (len(chords) + 1)
        a[-1] = F(2)
        for u, v in zip(C, C[1:] + C[:1]):
            if u > v:
                a[-1] -= 1
            e = min(u, v), max(u, v)
            if e in col:
                a[col[e]] += 1 if u < v else -1
        for j, r in sorted(rows.items()):
            if a[j]:
                a = [x - a[j] * y for x, y in zip(a, r)]
        j = next((j for j, x in enumerate(a[:-1]) if x), None)
        if j is None:
            assert not a[-1]  # half-integral traversal costs always balance squares
        else:
            rows[j] = [x / a[j] for x in a]
    free = [j for j in range(len(chords)) if j not in rows]
    ranges = []
    for j in free:
        u, v = chords[j]
        P = nx.shortest_path(tree, v, u)
        base = sum(x > y for x, y in pairwise(P))
        ranges.append(range(2 - base, len(P) - 1 - base))
    for vals in product(*ranges):
        z = [0] * len(chords)
        for j, v in zip(free, vals):
            z[j] = v
        for j, a in sorted(rows.items(), reverse=True):
            v = a[-1] - sum(a[i] * z[i] for i in range(j + 1, len(z)))
            if v.denominator != 1:
                break
            z[j] = int(v)
        else:
            W = nx.DiGraph()
            W.add_nodes_from(G)
            W.add_node(-1)
            for u, v in edges:
                b = z[col[u, v]] if (u, v) in col else 0
                W.add_weighted_edges_from([(u, v, b), (v, u, 1 - b)])
            W.add_weighted_edges_from([(-1, v, 0) for v in G])
            try:
                h = nx.single_source_bellman_ford_path_length(W, -1)
            except nx.NetworkXUnbounded:
                continue
            D = nx.DiGraph()
            D.add_nodes_from(G)
            for u, v in edges:
                cost = W[u][v]["weight"] + h[u] - h[v]
                assert cost in (0, 1)
                D.add_edge(u, v) if not cost else D.add_edge(v, u)
            if hasse(D):
                return D, len(free)
    return None, len(free)


def brute(G):
    # Generate all acyclic orientations by permutations, testing shortcuts directly.
    for perm in permutations(G):
        seen = {}
        for v in perm:
            pred = [u for u in G[v] if u in seen]
            if any(seen[u].intersection(pred) for u in pred):
                break
            seen[v] = set(pred).union(*(seen[u] for u in pred))
        else:
            return True
    return False


if __name__ == "__main__":
    tally = Counter()
    for g in nx.graph_atlas_g():
        D, d = solve(g)
        assert (D is not None) == brute(g)
        tally["atlas"] += 1
        if d is not None:
            tally["triangle-free"] += 1
            tally["accepted"] += D is not None
    groetzsch = nx.mycielski_graph(4)
    assert solve(groetzsch)[0] is None
    print(dict(tally), "Groetzsch rejected, d =", solve(groetzsch)[1])
