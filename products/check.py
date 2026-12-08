"""Exhaust the finite descent on pairs of three-element forks.

Each factor is a two-leaf fork or its dual. H_y is the third iterate
of f_y. It fixes comparable starts after iteration and may still swap
the leaves, so the sequence in the proof genuinely need not be constant.
Only the finite descent is tested, not the compactness argument.
"""

from collections import Counter
from itertools import product


def fork(dual):
    return lambda a, b: a == b or (b == 0 if dual else a == 0)


def maps(points, covers, le):
    for values in product(range(3), repeat=len(points)):
        if all(le(values[i], values[j]) for i, j in covers):
            yield dict(zip(points, values))


def check(p, q, stats):
    points = list(product(range(3), repeat=2))
    covers = [
        (i, j)
        for i, (a, b) in enumerate(points)
        for j, (c, d) in enumerate(points)
        if p(a, c) and q(b, d) and ((a == c) != (b == d))
    ]
    second = list(maps(points, covers, q))
    for f in maps(points, covers, p):
        h = {(x, y): f[f[f[x, y], y], y] for x, y in points}
        nonidempotent = any(h[h[x, y], y] != h[x, y] for x, y in points)
        for a, t in points:
            if p(a, f[a, t]) or p(f[a, t], a):
                assert f[h[a, t], t] == h[a, t]
        for g in second:
            stats["maps"] += 1
            stats["nonidempotent_H"] += nonidempotent
            for x, y in points:
                # Start with R_0 = H^2. The initial path has length <= 2.
                if g[h[h[x, y], y], y] != y:
                    continue
                stats["starts"] += 1
                b = next(u for u in range(3) if f[u, y] == u)
                path = [x, b] if p(x, b) or p(b, x) else [x, 0, b]
                t = y
                for j in range(3):
                    z = path[0]
                    for _ in range(2 - j):
                        z = h[z, t]
                    assert g[z, t] == t
                    assert f[path[-1], t] == path[-1]
                    if path[0] == path[-1]:
                        assert f[z, t] == z
                        break
                    assert j < 2
                    u, v = path[:2]
                    up = p(u, v)
                    assert up or p(v, u)
                    stats["up_steps" if up else "down_steps"] += 1
                    candidates = []
                    for w in range(3):
                        z = v
                        for _ in range(2 - j):
                            z = h[z, w]
                        if g[z, w] == w and (q(t, w) if up else q(w, t)):
                            candidates.append(w)
                    assert candidates
                    t = candidates[0]
                    path = [h[r, t] for r in path[1:]]
                else:
                    raise AssertionError("descent ran past the diameter")


if __name__ == "__main__":
    stats = Counter()
    for dual_p, dual_q in product([False, True], repeat=2):
        check(fork(dual_p), fork(dual_q), stats)
    print(dict(sorted(stats.items())))
