"""Test the exact winding threshold using the general recognition algorithm."""

from check import solve, hasse
import networkx as nx
from itertools import pairwise


def example(m, r):
    G = nx.Graph()
    inc = {}

    def edge(u, v, w):
        assert not G.has_edge(u, v)
        G.add_edge(u, v)
        inc[u, v] = w
        inc[v, u] = -w

    def ring(n, w):
        a = list(range(len(G), len(G) + n))
        for u, v in pairwise(a + [a[0]]):
            edge(u, v, w)
        return a

    a = ring(m, 1)
    for t in range(r):
        k = 3**t
        b = ring(3 * m, k)
        c = ring(m, 3 * k)
        for i, v in enumerate(b):
            edge(a[i % m], v, 0)
        for j, v in enumerate(c):
            edge(b[3 * j], v, k)
            edge(b[3 * j + 2], v, -k)
        a = c

    def period(C):
        return sum(inc[x, y] for x, y in pairwise(C + [C[0]]))

    assert period(a) == m * 3**r
    for C in nx.cycle_basis(G):
        assert period(C) % m == 0 and (period(C) // m - len(C)) % 2 == 0
    short = list(nx.chordless_cycles(G, length_bound=4))
    assert len(short) == 5 * m * r and all(
        len(C) == 4 and period(C) == 0 for C in short
    )
    return G


if __name__ == "__main__":
    cases = [(m, r) for r in (0, 1, 2) for m in (5, 7, 9, 11, 13, 15)] + [
        (29, 3),
        (31, 3),
    ]
    for m, r in cases:
        G = example(m, r)
        D, d = solve(G)
        assert d == 1 and (D is not None) == (m >= 3**r + 4)
        if D is not None:
            assert hasse(D)
    print(len(cases), "winding thresholds verified")
