"""Prime-power congruences for Dedekind numbers. Python 3.10+."""

import json
from collections import Counter
from functools import lru_cache
from pathlib import Path
from sys import argv


@lru_cache(maxsize=1024)
def action(perm):
    out = [0]
    for j in perm:
        out += [x | (1 << j) for x in out]
    return out


def quotient(n, gens):
    """Number orbits by least member, then form all principal ideals."""
    m = 1 << n
    acts = [action(tuple(g)) for g in gens]
    ids = [-1] * m
    down = []
    for r in range(m):
        if ids[r] >= 0:
            continue
        i = len(down)
        ids[r] = i
        orbit = [r]
        for x in orbit:
            for a in acts:
                y = a[x]
                if ids[y] == -1:
                    orbit.append(y)
                    ids[y] = i
        bits = 1 << i
        x = r
        while x:
            b = x & -x
            bits |= down[ids[r ^ b]]
            x ^= b
        down.append(bits)
    return tuple(down)


def ones(s):
    while s:
        b = s & -s
        yield b.bit_length() - 1
        s ^= b


def ideals(down):
    # Split on a maximal orbit in reverse linear extension order.
    @lru_cache(None)
    def rec(s):
        if not s:
            return 1
        j = s.bit_length() - 1
        return rec(s ^ (1 << j)) + rec(s & ~down[j])

    val = rec((1 << len(down)) - 1)
    rec.cache_clear()
    return val


def antichains(d):
    # Antichains: select the least remaining point, remove its upset, or skip it.
    up = [0] * len(d)
    for i, a in enumerate(d):
        for j in ones(a):
            up[j] |= 1 << i

    @lru_cache(None)
    def count(s):
        if not s:
            return 1
        b = s & -s
        return count(s ^ b) + count(s & ~up[b.bit_length() - 1])

    value = count((1 << len(d)) - 1)
    count.cache_clear()
    return value


def collect(path):
    _, n, p, k = path.stem.split("-")
    n, p, k = int(n), int(p), int(k)
    parts = Counter()
    for line in path.read_text().splitlines():
        _index, coef, gens = json.loads(line)
        if coef % (p**k):
            parts[quotient(n, gens)] += coef
    parts = {q: c for q, c in parts.items() if c % (p**k)}
    return n, p, k, parts


def calculate(path, audit=False):
    n, p, k, parts = collect(path)
    total = 0
    rows = []
    for q in sorted(parts, key=lambda x: (len(x), x)):
        val = antichains(q)
        if audit:
            assert val == ideals(q), (len(q), val)
        total += val * parts[q]
        rows.append((len(q), parts[q], val))
    mod = p**k
    print(f"D({n}) mod {mod} = {total % mod} ({len(rows)} quotients)", flush=True)
    if n == 10:
        path = path.with_name(f"counts-{mod}.txt")
        report = "# orbits  coefficient  fixed-antichains\n"
        report += "".join(f"{a:8} {b:12} {c:17}\n" for a, b, c in rows)
        if "--record" in argv:
            path.write_text(report)
        else:
            assert path.read_text() == report
    return total % mod


if __name__ == "__main__":
    assert __debug__, "Run with assertions enabled"
    known = {8: 56130437228687557907788, 9: 286386577668298411128469151667598498812366}
    for n, p, k in [(8, 2, 3), (9, 2, 3), (9, 3, 2), (10, 2, 3), (10, 3, 2)]:
        src = Path(__file__).with_name(f"groups-{n}-{p}-{k}.jsonl")
        residue = calculate(src, "--audit" in argv)
        if n in known:
            assert residue == known[n] % (p**k)
        else:
            assert residue == {8: 0, 9: 7}[p**k]
    assert [x for x in range(106, 2520, 210) if x % 8 == 0 and x % 9 == 7] == [736]
    print("Combined with D(10) = 106 mod 210, the result is 736 mod 2520.")
