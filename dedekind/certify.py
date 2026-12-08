"""Independent verification of the subgroup and orbit data using only Python."""

import json
from itertools import product
from pathlib import Path

from count import quotient


def mul(a, b):
    return tuple(a[i] for i in b)


def closure(n, gens):
    e = tuple(range(n))
    seen = {e}
    todo = [e]
    for g in todo:
        for a in gens:
            h = mul(g, a)
            if h not in seen:
                todo.append(h)
                seen.add(h)
    return frozenset(seen)


def children(group, p, n):
    # In a p-group every maximal subgroup is an index-p kernel.
    # Build a generating set greedily, then try all generator images in F_p.
    gens = []
    cur = closure(n, gens)
    for g in sorted(group):
        if g not in cur:
            gens.append(g)
            cur = closure(n, gens)
    e = tuple(range(n))
    table = {g: [mul(g, a) for a in gens] for g in group}
    for images in product(range(p), repeat=len(gens)):
        if not any(images):
            continue
        values = {e: 0}
        todo = [e]
        for g in todo:
            for h, x in zip(table[g], images):
                val = (values[g] + x) % p
                if h in values:
                    if val != values[h]:
                        break
                else:
                    values[h] = val
                    todo.append(h)
            else:
                continue
            break
        else:
            assert len(values) == len(group)
            yield frozenset(g for g in group if not values[g])


def direct(n, H):
    """Apply every permutation and compare orbit representatives by inclusion."""
    which = {}
    reps = []
    for s in range(1 << n):
        if s in which:
            continue
        for g in H:
            t = sum(1 << g[i] for i in range(n) if s >> i & 1)
            which[t] = len(reps)
        reps.append(s)
    return tuple(
        sum(1 << j for j in {which[t] for t in range(1 << n) if t & s == t})
        for s in reps
    )


def verify(path):
    _, n, p, k = path.stem.split("-")
    n, p, k = map(int, (n, p, k))
    records = {}
    for line in path.read_text().splitlines():
        index, weight, gens = json.loads(line)
        assert all(sorted(g) == list(range(n)) for g in gens)
        H = closure(n, gens)
        assert H not in records
        assert direct(n, H) == quotient(n, gens)
        records[H] = (index, weight)
    G = max(records, key=len)
    assert len(G) > 1 and len(G) == p ** (
        len_base := sum(n // p**i for i in range(1, n + 1))
    )
    assert len_base >= k - 1
    layer = {G}
    allgroups = set()
    for i in range(k):
        allgroups.update(layer)
        for H in layer:
            assert records[H][0] == p**i
            assert sum(w for J, (_, w) in records.items() if J <= H) == 1
        if i + 1 < k:
            layer = {L for H in layer for L in children(H, p, n)}
    assert allgroups == set(records)
    print(path.name, len(records), "subgroups verified")


if __name__ == "__main__":
    for f in sorted(Path(__file__).parent.glob("groups-*.jsonl")):
        verify(f)
