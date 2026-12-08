"""Generate the minimal-automorphic section automaton. See sections.md."""

from pathlib import Path
from sys import argv
from functools import cache
from itertools import product

end = 2


def less(x, y, bit):
    a, b = divmod(x, 3)
    c, d = divmod(y, 3)
    return c - a > 1 or (c - a == 1 and (b == d or (bit == 1 and d == (b + 1) % 3)))


@cache
def choices(a, b):
    return tuple(
        sum(
            1 << y
            for y in range(9)
            if (y // 3 != 0 or a != end)
            and (y // 3 != 2 or b != end)
            and y != x + 3
            and not less(y, x + 3, a)
            and not less(x + 3, y, b)
        )
        for x in range(3)
    )


def bits(s):
    while s:
        k = s & -s
        yield k.bit_length() - 1
        s -= k


@cache
def bound(a, b, c, x, t):
    # x relative to row i-1, targets in row i+t-1 through i+t+1.
    return sum(
        1 << y
        for y in range(9)
        if x == y + 3 * t or less(x, y + 3 * t, (a, b, c)[x // 3])
    )


@cache
def advance(a, b, c, s):
    limits, used = s
    dom = [list(bits(v & u)) for v, u in zip(limits, choices(a, b))]
    ans = set()
    for im in product(*dom):
        occ = used
        for x in im:
            if occ < 0 or occ >> x & 1:
                occ = -1
                break
            occ |= 1 << x
        L = [*limits[3:], 511, 511, 511]
        for t in range(1, 4):
            for x in range(3):
                mask = bound(a, b, c, im[x], t)
                for y in range(3):
                    if t > 1 or less(x, y + 3, b):
                        L[3 * t - 3 + y] &= mask
        if all(u & v for u, v in zip(L, choices(b, c))) and all(L):
            ans.add((tuple(L), occ >> 3))
    return frozenset(ans)


def finish(a, states):
    for limits, used in states:
        for im in product(*(bits(v & u) for v, u in zip(limits, choices(a, end)))):
            if used < 0 or len(set(im)) < 3 or any(used >> x & 1 for x in im):
                return True
    return False


def dfa():
    init = (end, 1, frozenset([((511,) * 9, 0)]))
    Q = [init]
    ix = {init: 0}
    aut = []
    for a, b, states in Q:
        out = []
        for c in (0, 1, end):
            ns = frozenset().union(*(advance(a, b, c, s) for s in states))
            if c == end:
                out.append(int(b == 1 and not finish(b, ns)))
            else:
                v = (b, c, ns)
                if v not in ix:
                    ix[v] = len(Q)
                    Q.append(v)
                out.append(ix[v])
        aut.append(out)
    return aut


def minimize(aut):
    old = [0] * len(aut)
    while True:
        indices = {}
        new = []
        for l, r, b in aut:
            t = (old[l], old[r], b)
            new.append(indices.setdefault(t, len(indices)))
        if old == new:
            return list(indices)
        old = new


def brute(w):
    """Independent depth first search on the actual poset, no window."""
    vertices = range(3 * (len(w) + 1))

    def le(x, y):
        i, a = divmod(x, 3)
        j, b = divmod(y, 3)
        if j == i + 1:
            return (b - a) % 3 <= w[i]
        return x == y or j >= i + 2

    pred = [[j for j in range(i) if le(j, i)] for i in vertices]
    dom = [[j for j in vertices if not le(i, j) and not le(j, i)] for i in vertices]
    f = []

    def collision():
        i = len(f)
        if i == len(vertices):
            return len(set(f)) < i
        for y in dom[i]:
            if all(le(f[x], y) for x in pred[i]):
                f.append(y)
                if collision():
                    return True
                f.pop()
        return False

    return not collision()


if __name__ == "__main__":
    aut = dfa()
    A = minimize(aut)
    assert (len(aut), len(A)) == (485, 39)
    contents = "# state  on-0  on-1  accept\n" + "".join(
        f"{i:7d}{x:6d}{y:6d}{v:8d}\n" for i, (x, y, v) in enumerate(A)
    )
    path = Path(__file__).with_name("states.txt")
    if "--record" in argv:
        path.write_text(contents)
    else:
        assert path.read_text() == contents

    def accept(w):
        i = 0
        assert w[0] == 1
        for c in w[1:]:
            i = A[i][c]
        return bool(A[i][2])

    assert A[8] == (8, 8, 0)
    S = {8}
    for _ in range(5):
        S = {j for j, (x, y, _) in enumerate(A) if x in S or y in S}
    assert len(S) == len(A)
    counts = []
    for h in range(1, 13):
        total = 0
        for suffix in product((0, 1), repeat=h - 1):
            w = (1,) + suffix
            b = accept(w)
            if not w[-1]:
                assert not b
            else:
                assert b == accept(w[::-1])
                if h <= (7 if "--deep" in argv else 5):
                    assert b == brute(w), w
            total += b
        counts.append(total)
    assert counts == [1, 1, 0, 3, 2, 7, 12, 19, 43, 60, 134, 211]
    for h in range(1, 201):
        assert accept((1,) * h) == (h % 3 != 0)
    print("39 states. Minimal word counts:", counts)
