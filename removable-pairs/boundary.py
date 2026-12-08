"""Six-middle-point lemma. Standard Python 3.10+, no saved certificates.

Triple masks use six bits. Families of triples use 20 bits. The final
verifier constructs actual orders and checks their entire intersection.
"""
from itertools import combinations, combinations_with_replacement, permutations, product


X = tuple(range(6))
TRIPLES = tuple(sum(1 << i for i in t) for t in combinations(X, 3))
BIT = {t: 1 << i for i, t in enumerate(TRIPLES)}
CONTAIN = tuple(sum(BIT[t] for t in TRIPLES if t >> x & 1) for x in X)
PREFIXES = tuple(permutations(X, 3))
PERMS = tuple(permutations(X))


def elements(t):
    return tuple(x for x in X if t >> x & 1)


def rows(f):
    return [t for t in TRIPLES if f & BIT[t]]


def coverage(p):
    """For each x, which triples T have x strictly before all of T?"""
    used = 0
    result = [0] * 6
    for x in p:
        used |= 1 << x
        result[x] = sum(BIT[t] for t in TRIPLES if not t & used)
    return result


COV = {p: coverage(p) for p in PREFIXES}


def covered(prefixes):
    """All triples whose three nonmembers are individually witnessed."""
    mask = (1 << 20) - 1
    for x in X:
        ok = CONTAIN[x]
        for p in prefixes:
            ok |= COV[p][x]
        mask &= ok
    return mask


def image(t, p):
    return sum(1 << p[x] for x in elements(t))


ACTION = {p: tuple(BIT[image(t, p)] for t in TRIPLES) for p in PERMS}


def rename(f, p):
    return sum(bit for i, bit in enumerate(ACTION[p]) if f >> i & 1)


def orbit(f):
    return {rename(f, p) for p in PERMS}


def candidates():
    # Relabel the first prefix to 012. Ignoring antichain constraints here
    # enlarges the collection, which is safe for an upper-bound proof.
    normalized = set()
    for b, c in combinations_with_replacement(PREFIXES, 2):
        f = covered(((0, 1, 2), b, c))
        if all((f & h).bit_count() >= 2 for h in CONTAIN):
            normalized.add(f)
    # The union is permutation-invariant. A representative contained in
    # a family already present may be skipped together with its orbit.
    maximal = set()
    for f in sorted(normalized, key=lambda f: (-f.bit_count(), f)):
        if not any(f & g == f for g in maximal):
            maximal.update(orbit(f))
    assert all(any(f & g == f for g in maximal) for f in normalized)
    assert len(maximal) == 3540
    return maximal


def representatives(families):
    todo = set(families)
    while todo:
        f = min(todo)
        yield f
        todo -= orbit(f)


def templates(blocks, separate):
    """Retain one prefix list for each maximal covered family.

    For lower prefixes, demand both middle-point orientations even before
    choosing the order of the suffixes. This restriction just prunes search.
    """
    out = {}
    for H in product(*(permutations(elements(t)) for t in blocks)):
        if separate and not all(
            any(i in h and (j not in h or h.index(i) < h.index(j)) for h in H)
            for i, j in permutations(X, 2)
        ):
            continue
        out[covered(H)] = H
    return {f: h for f, h in out.items() if not any(f != g and f & g == f for g in out)}


def verify(a, b, heads, tails):
    """Construct four extensions, then intersect predecessor sets directly."""
    lower, upper = rows(a), rows(b)
    m = len(lower)
    n = 6 + m + len(upper)
    minima = list(range(6, 6 + m))
    maxima = list(range(6 + m, n))
    expected = [0] * n
    for v, t in zip(minima, lower):
        for i in elements(t):
            expected[i] |= 1 << v
    for v, t in zip(maxima, upper):
        expected[v] = t | sum(1 << z for z in minima)
    intersection = [(1 << n) - 1] * n
    for h, r in zip(heads, tails):
        def half(prefix, family, labels):
            # A row disjoint from the prefix enters at the cut.
            buckets = [[] for _ in range(4)]
            for v, t in zip(labels, family):
                k = next((k for k, i in enumerate(prefix) if t >> i & 1), 3)
                buckets[k].append(v)
            for k, i in enumerate(prefix):
                buckets[k].append(i)
            return sum(buckets, [])
        order = half(h, lower, minima) + half(r, upper, maxima)[::-1]
        assert sorted(order) == list(range(n))
        seen = 0
        for x in order:
            intersection[x] &= seen
            seen |= 1 << x
    assert intersection == expected


def main():
    if not __debug__:
        raise SystemExit('Run without -O. This verifier uses assertions.')
    families = candidates()
    reps = tuple(representatives(families))
    assert len(reps) == 8
    remaining = {a: set(families) for a in reps}
    # Five sufficient patterns found by search. Each integer is a subset of X.
    # Exhaustiveness of these patterns is unnecessary.
    patterns = [(7, 25, 42, 52), (7, 7, 56, 56), (7, 11, 52, 56),
                (7, 7, 25, 42), (7, 11, 21, 38)]
    verified = 0
    for blocks in patterns:
        lower = templates(blocks, True)
        upper = templates(tuple(63 ^ t for t in blocks), False)
        for p in PERMS:
            def translate(H):
                return tuple(tuple(p[i] for i in h) for h in H)
            low = [(rename(f, p), H) for f, H in lower.items()]
            up = [(rename(f, p), H) for f, H in upper.items()]
            for a, todo in remaining.items():
                if not todo:
                    continue
                head = next((h for f, h in low if a & f == a), None)
                if head is None:
                    continue
                for b in list(todo):
                    tail = next((h for f, h in up if b & f == b), None)
                    if tail is not None:
                        verify(a, b, translate(head), translate(tail))
                        todo.remove(b)
                        verified += 1
        print('pattern', blocks, 'cumulative verified', verified, flush=True)
    assert not any(remaining.values()) and verified == 8 * 3540
    print('All', verified, 'four-order intersections verified.')


if __name__ == '__main__':
    main()
