"""Prime-power refinements by multichain counting and order duality."""

from collections import Counter
from itertools import combinations
import json
from pathlib import Path
import subprocess
from sys import argv
from tempfile import TemporaryDirectory
from certify import closure, children
from count import quotient, ones, antichains
from signed import data, fixed

root = Path(__file__).resolve().parent


def certify_signed(n, k, rows):
    records = {}
    for index, w, gens in rows:
        assert all(
            sorted(g) == list(range(n + 2)) and set(g[n:]) == {n, n + 1} for g in gens
        )
        H = closure(n + 2, gens)
        assert H not in records
        records[H] = (index, w)
    G = max(records, key=len)
    assert len(G) == 2 ** (1 + sum(n // 2**i for i in range(1, n + 1)))
    layer = {G}
    seen = set()
    for i in range(k):
        seen.update(layer)
        for H in layer:
            assert records[H][0] == 2**i
            assert sum(w for J, (_, w) in records.items() if J <= H) == 1
        if i + 1 < k:
            layer = {J for H in layer for J in children(H, 2, n + 2)}
    assert seen == set(records)


def split(n, gens):
    H = closure(n, gens)
    for l in (3, 2, 1):
        for a in combinations(range(n), l):
            if not all({g[i] for i in a} == set(a) for g in gens):
                continue
            b = [i for i in range(n) if i not in a]
            A = {tuple(g[i] for i in a) for g in H}
            B = {tuple(g[i] for i in b) for g in H}
            if len(A) != l or len({x[0] for x in A}) != l or len(A) * len(B) != len(H):
                continue
            return l + 1, quotient(n - l, [[b.index(g[i]) for i in b] for g in gens])
    raise ValueError("no independent chain factor")


def chains(exe, q, h):
    inp = f"{len(q)} {h}\n" + "".join(" ".join(map(str, ones(x))) + " -1\n" for x in q)
    return tuple(map(int, subprocess.check_output([exe], input=inp, text=True).split()))


def dual(q):
    n = len(q)
    return tuple(
        sum(1 << (n - 1 - j) for j, row in enumerate(q) if row >> i & 1)
        for i in reversed(range(n))
    )


def calculate(exe, n, p, k, residue):
    signed = p == 2
    tag = "signed" if signed else "groups"
    rows = [
        json.loads(line)
        for line in (root / f"{tag}-{n}-{p}-{k}.jsonl").read_text().splitlines()
    ]
    if signed:
        certify_signed(n, k, rows)
    weights = Counter()
    generators = {}
    mod = p**k
    for _, w, g in rows:
        if w % mod == 0:
            continue
        q = data(n, g) if signed else (quotient(n, g), ())
        if q is None:
            continue
        weights[q] += w
        generators[q] = [x[:n] for x in g]
    total = 0
    trace = ["# orbits duality weight fixed-count"]
    for q in sorted(weights, key=lambda q: (not bool(q[1]), len(q[0]), q)):
        d, star = q
        w = weights[q]
        if w % mod == 0:
            continue
        if star:
            v = fixed(d, star)
            if "--audit" in argv:
                assert v == fixed(d, star, True)
        elif (signed and n != 11) or (n == 12 and len(d) <= 176):
            v = antichains(d)
        else:
            h, base = split(n, generators[q])
            assert h * len(base) == len(d)
            size, v = chains(exe, base, h)
            if "--audit" in argv:
                assert (size, v) == chains(exe, dual(base), h)
                assert size == antichains(base)
            if len(d) <= 128:
                assert v == antichains(d)
        total += w * v
        trace.append(f"{len(d)} {int(bool(star))} {w} {v}")
    print(n, mod, len(rows), len(trace) - 1, total, total % mod, flush=True)
    assert total % mod == residue
    if n >= 10:
        file = root / f"lift-{n}-{mod}.txt"
        contents = "\n".join(trace) + "\n"
        if "--record" in argv:
            file.write_text(contents)
        else:
            assert file.read_text() == contents
    return total % mod


if __name__ == "__main__":
    assert __debug__
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "chains"
        subprocess.run(
            ["g++", "-std=c++17", "-O3", root / "chains.cpp", "-o", exe], check=True
        )
        for n, p, k, r in [
            (10, 3, 3, 16),
            (11, 3, 2, 6),
            (8, 2, 4, 12),
            (9, 2, 4, 14),
            (10, 2, 4, 0),
            (11, 2, 3, 1),
            (12, 3, 2, 0),
            (12, 2, 2, 0),
            (13, 3, 1, 1),
            (15, 3, 1, 1),
        ]:
            calculate(exe, n, p, k, r)
    assert [x for x in range(106, 15120, 210) if x % 16 == 0 and x % 27 == 16] == [
        10816
    ]
    assert [x for x in range(117, 2520, 210) if x % 8 == 1 and x % 9 == 6] == [537]
    assert [x for x in range(12, 180, 30) if x % 4 == 0 and x % 9 == 0] == [72]
