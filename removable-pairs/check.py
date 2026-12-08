"""Check the incomparable-pair argument. No dependencies. Run with Python 3.10+."""

import sys
from collections import Counter
from itertools import combinations, permutations


def orders(n):
    """All transitive strict orders contained in the numerical order, as downsets."""
    if n == 0:
        yield ()
        return
    for D in orders(n - 1):
        for mask in range(1 << (n - 1)):
            s = frozenset(i for i in range(n - 1) if mask >> i & 1)
            if all(D[i] <= s for i in s):
                yield D + (s,)


def dual(D):
    return tuple(
        frozenset(j for j in range(len(D)) if i in D[j]) for i in range(len(D))
    )


def losses(D, U, p, q):
    V = set(range(len(D)))
    Z = V - {p, q} - D[p] - D[q] - U[p] - U[q]
    A = D[p] & D[q]
    B = U[p] & U[q]
    return {(z, a) for z in Z for a in A if a not in D[z]} | {
        (b, z) for z in Z for b in B if b not in U[z]
    }


def check_split(D, U, p, q, count):
    V = set(range(len(D)))
    bad = losses(D, U, p, q)
    R = V - {p, q}

    def split(L, x, y):
        return (
            [z for z in L if z in D[x]]
            + [x]
            + [z for z in L if z not in D[x] | U[y]]
            + [y]
            + [z for z in L if z in U[y]]
        )

    for L in permutations(R):
        if any(i in D[j] for k, i in enumerate(L) for j in L[:k]):
            continue
        F, G = split(L, p, q), split(L, q, p)
        for K in (F, G):
            assert set(K) == V and len(K) == len(V)
            assert all(K.index(i) < K.index(j) for j in V for i in D[j])
        for x in (p, q):
            for y in V - {x} - D[x] - U[x]:
                assert (F.index(x) < F.index(y)) != (G.index(x) < G.index(y))
        gone = {
            (i, j)
            for k, i in enumerate(L)
            for j in L[k + 1 :]
            if F.index(j) < F.index(i) and G.index(j) < G.index(i)
        }
        assert gone == {(i, j) for i, j in bad if L.index(i) < L.index(j)}
        count["extensions"] += 1


def check_local(D, U, count):
    V = set(range(len(D)))
    A = {v for v in V if not D[v]}
    B = {v for v in V if not U[v]}
    M = V - A - B
    for a in A:
        I = V - {a} - U[a]
        F = sorted(i for i in I if not I & U[i])
        if len(F) == 1:
            assert not losses(D, U, a, F[0])
            count["principal"] += 1
        if len(F) != 2:
            continue
        for u, v in permutations(F):

            def certify(x, y, i, j):
                # In every extension with i before j, each loss (s,t)
                # is impossible, since t <= i < j <= s.
                assert i != j and i not in D[j] | U[j]
                assert not {x, y} & {i, j}
                assert all(
                    (t == i or t in D[i]) and (s == j or s in U[j])
                    for s, t in losses(D, U, x, y)
                )

            for w in D[u] - D[v]:
                certify(a, u, v, w)
                count["lower_witness"] += 1
            if D[u] == D[v]:
                for b in B - U[u] - {u, v, a}:
                    certify(u, b, v, a)
                    count["max_witness"] += 1
            if U[u] <= U[v]:
                assert not losses(D, U, a, u)
                count["nested"] += 1
    if len(A) == 1 or any(b not in U[a] for a in A for b in B):
        return
    if any(U[x] <= U[y] for x, y in permutations(A, 2)):
        return
    if any(U[m] & M for m in M):
        return
    for a in A:
        J = M - U[a]
        if len(J) <= 2:
            assert all(U[w] & J for w in A - {a})
            assert J or (A == {a} and not M)
            count["three_level_reduced"] += 1


def main(n):
    count = Counter()
    for k in range(3, n + 1):
        for D in orders(k):
            U = dual(D)
            count["orders"] += 1
            check_local(D, U, count)
            if k <= 6:
                for p, q in combinations(range(k), 2):
                    if p not in D[q]:
                        check_split(D, U, p, q, count)
        print(k, dict(sorted(count.items())), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
