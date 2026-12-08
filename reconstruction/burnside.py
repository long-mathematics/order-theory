"""Independent count of row/column permutation orbits with minimum degree two."""

import sys
from collections import Counter
from itertools import product
from math import comb, factorial, gcd, prod


def partitions(n, bound):
    if n == 0:
        yield ()
    for k in range(1, min(bound, n) + 1):
        for tail in partitions(n - k, k):
            yield (k,) + tail


def multiplicity(part):
    return factorial(sum(part)) // prod(
        j**m * factorial(m) for j, m in Counter(part).items()
    )


def fixed(rows, cols):
    # All rows in a permutation cycle have the same degree, likewise columns.
    dp = {(0,) * len(cols): 1}
    for r in rows:
        choices = Counter()
        gs = [gcd(r, c) for c in cols]
        for ks in product(*(range(g + 1) for g in gs)):
            if sum(k * c // g for k, c, g in zip(ks, cols, gs)) >= 2:
                inc = tuple(min(2, k * r // g) for k, g in zip(ks, gs))
                choices[inc] += prod(comb(g, k) for g, k in zip(gs, ks))
        nxt = Counter()
        for u, w in dp.items():
            for v, y in choices.items():
                nxt[tuple(min(2, i + j) for i, j in zip(u, v))] += w * y
        dp = nxt
    return dp[(2,) * len(cols)]


def count(a, b):
    z = sum(
        multiplicity(x) * multiplicity(y) * fixed(x, y)
        for x in partitions(a, a)
        for y in partitions(b, b)
    )
    result, rem = divmod(z, factorial(a) * factorial(b))
    assert rem == 0
    return result


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(count(*map(int, sys.argv[1:])))
    else:
        for a, b in [(5, 5), (6, 5), (6, 6)]:
            print(a, b, count(a, b))
