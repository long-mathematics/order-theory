"""Include order duality as an additional central involution."""

from functools import cache
from certify import closure
from count import action, antichains, ones


def data(n, gens):
    # Two extra letters record the duality bit.
    H = closure(n + 2, gens)
    dual = next((g[:n] for g in H if g[n] != n), None)
    K = [action(g[:n]) for g in H if g[n] == n]
    ids = [-1] * (1 << n)
    d = []
    reps = []
    for s in range(1 << n):
        if ids[s] >= 0:
            continue
        i = len(d)
        reps.append(s)
        for g in K:
            ids[g[s]] = i
        ideal = 1 << i
        for j in ones(s):
            ideal |= d[ids[s ^ (1 << j)]]
        d.append(ideal)
    if dual is None:
        return tuple(d), ()
    r = action(dual)
    star = tuple(ids[r[s] ^ ((1 << n) - 1)] for s in reps)
    if any(i == j for i, j in enumerate(star)):
        return None
    assert all(star[j] == i for i, j in enumerate(star))
    return tuple(d), star


def fixed(d, star, reverse=False):
    if not star:
        return antichains(d)
    u = [0] * len(d)
    for i, a in enumerate(d):
        for j in ones(a):
            u[j] |= 1 << i
    assert all(
        u[star[i]] == sum(1 << star[j] for j in ones(d[i])) for i in range(len(d))
    )
    masks = [d[i] | u[star[i]] if not d[i] & u[star[i]] else 0 for i in range(len(d))]
    s = (1 << len(d)) - 1
    for i, a in enumerate(masks):
        if not a:
            s &= ~masks[star[i]]

    @cache
    def rec(s):
        if not s:
            return 1
        i = (s.bit_length() - 1) if reverse else ((s & -s).bit_length() - 1)
        return rec(s & ~masks[i]) + rec(s & ~masks[star[i]])

    val = rec(s)
    rec.cache_clear()
    return val
