"""Odd-index Dedekind parity from self-duality and binary tree symmetries."""

from functools import cache
from itertools import combinations

from count import action


def generators(n):
    # Flip the halves of each aligned power-of-two block.
    h = 1
    while 2 * h <= n:
        for start in range(0, n - 2 * h + 1, 2 * h):
            yield tuple(i ^ h if start <= i < start + 2 * h else i for i in range(n))
        h *= 2


def orbits(n):
    acts = [action(p) for p in generators(n)]
    seen = set()
    out = []
    for s in range(1 << n):
        if s in seen:
            continue
        O = [s]
        seen.add(s)
        for t in O:
            for perm in acts:
                u = perm[t]
                if u not in seen:
                    seen.add(u)
                    O.append(u)
        out.append(O)
    return out


def intersecting_antichains(V):
    """Independent sets in the conflict graph of potential minimal orbits."""
    bad = [1 << i for i in range(len(V))]
    for i, j in combinations(range(len(V)), 2):
        a = V[i][0]
        if any((a & b) in (0, a, b) for b in V[j]):
            bad[i] |= 1 << j
            bad[j] |= 1 << i

    @cache
    def count(s):
        if not s:
            return 1
        i = (s & -s).bit_length() - 1
        return count(s ^ (1 << i)) + count(s & ~bad[i])

    total = count((1 << len(V)) - 1)
    count.cache_clear()
    return total


def intersecting_filters(V):
    """Independently include or exclude orbits of the entire upset."""
    lo = [0] * len(V)
    hi = [0] * len(V)
    ban = [0] * len(V)
    for i, A in enumerate(V):
        a = A[0]
        for j, B in enumerate(V):
            if any((a & b) == b for b in B):
                lo[i] |= 1 << j
                hi[j] |= 1 << i
            if any((a & b) == 0 for b in B):
                ban[i] |= 1 << j

    @cache
    def count(s):
        if not s:
            return 1
        i = s.bit_length() - 1
        return count(s & ~lo[i]) + count(s & ~(hi[i] | ban[i]))

    total = count((1 << len(V)) - 1)
    count.cache_clear()
    return total


def run(n):
    O = orbits(n - 1)
    # A fixed representative suffices by transitivity on each orbit.
    V = [A for A in O if all(A[0] & y for y in A)]
    total = intersecting_antichains(V)
    assert total == intersecting_filters(V)
    print(n, len(O), len(V), total, total % 2, flush=True)
    return total


if __name__ == "__main__":
    assert __debug__
    print("n  orbits  eligible  fixed  parity")
    for n, value in [
        (1, 1),
        (3, 2),
        (5, 3),
        (7, 36),
        (9, 20),
        (11, 12307),
        (13, 13159694),
        (17, 21059362435),
    ]:
        assert run(n) == value
