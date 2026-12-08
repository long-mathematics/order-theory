"""Reproduce the two-level reconstruction tests using Python 3.10+."""

import argparse
from collections import Counter, defaultdict
from itertools import combinations, permutations


def reps(a, b):
    """Represent rows by bit masks, mod row and column permutations."""
    choices = [i for i in range(1 << b) if i.bit_count() >= 2]
    actions = [
        [sum(1 << p[i] for i in range(b) if x >> i & 1) for x in range(1 << b)]
        for p in permutations(range(b))
    ]
    layer = {()}
    for m in range(1, a + 1):
        new = set()
        for A in sorted(layer):
            for x in choices:
                if A and x < A[-1]:
                    continue
                B = A + (x,)
                if m == a and min(c.bit_count() for c in transpose(B, b)) < 2:
                    continue
                if all(tuple(sorted(p[v] for v in B)) >= B for p in actions):
                    new.add(B)
        layer = new
    return sorted(layer)


def transpose(A, b):
    return tuple(sum(1 << i for i, x in enumerate(A) if x >> j & 1) for j in range(b))


def rank(vectors):
    """Exact column rank over Q by fraction-free elimination."""
    pivots = {}
    for v in vectors:
        for i in range(len(v)):
            x = v[i]
            if not x:
                continue
            if i not in pivots:
                pivots[i] = v
                break
            w = pivots[i]
            v = tuple(w[i] * a - x * b for a, b in zip(v, w))
    return len(pivots)


def profiles(A, b):
    deg = [x.bit_count() for x in A]
    return tuple(
        tuple(sorted(deg[i] for i in range(len(A)) if c >> i & 1))
        for c in transpose(A, b)
    )


def subtract_profile(before, after, k):
    """Return the histogram of PRE-deletion neighbor profiles by telescoping."""
    diff = Counter(before)
    diff.subtract(after)
    ans = Counter()
    for t in sorted(set(before), key=len, reverse=True):
        if diff[t]:
            assert diff[t] > 0 and k in t
            ans[t] = diff[t]
            s = list(t)
            s.remove(k)
            diff[tuple(s)] += diff.pop(t)
    assert not any(diff.values())
    return tuple(sorted(ans.elements()))


def possible(A, b, limit=5):
    # Stages 0..4 refer to the table in README.md. 5 means inconclusive.
    # Compute the full profiles from the input for convenience. The theorem
    # obtains them one by one from the opposite deck.
    B = profiles(A, b)
    cards = [A[:i] + A[i + 1 :] for i in range(len(A))]
    Ts = [profiles(C, b) for C in cards]
    S = [subtract_profile(B, T, x.bit_count()) for T, x in zip(Ts, A)]
    for i, x in enumerate(A):
        assert S[i] == tuple(sorted(t for j, t in enumerate(B) if x >> j & 1))
    for i, (C, T, x) in enumerate(zip(cards, Ts, A)):
        k = x.bit_count()
        cols = transpose(C, b)
        blocks = defaultdict(list)
        for j, t in enumerate(T):
            blocks[t].append(j)

        def mixed(js, x=x):
            return 0 < sum((x >> j) & 1 for j in js) < len(js)

        if all(
            not mixed([j for j, t in enumerate(T) if len(t) == d])
            for d in set(map(len, T))
        ):
            return 0
        if limit <= 1:
            continue
        active = [js for js in blocks.values() if mixed(js)]
        if not active:
            limit = 1
            continue
        if limit <= 2:
            continue
        if all(len({cols[j] for j in js}) == 1 for js in active):
            limit = 2
            continue

        def project(s, k=k):
            return tuple(sorted(tuple(d for d in t if d != k) for t in s))

        groups = defaultdict(list)
        for h, y in enumerate(C):
            label = project(t for j, t in enumerate(T) if y >> j & 1)
            groups[label].append(h)
        # Test reconstruction of the aggregate right hand sides independently.
        for label, I in groups.items():
            old = [s for g, s in enumerate(S) if g != i and project(s) == label]
            assert len(old) == len(I)
            pre = [t for s in old for t in s]
            post = [t for h in I for j, t in enumerate(T) if C[h] >> j & 1]
            rhs = subtract_profile(pre, post, k)
            assert rhs == tuple(
                sorted(
                    B[j] for h in I for j in range(b) if C[h] >> j & 1 and x >> j & 1
                )
            )
        stage = 3
        for js in active:
            mult = Counter(cols[j] for j in js)
            vectors = [
                (1,) + tuple(sum((v >> h) & 1 for h in I) for I in groups.values())
                for v in mult
            ]
            if rank(vectors) == len(vectors):
                continue
            # Test uniqueness of the observed integral solution, respecting bounds.
            # Known selected counts are used as a witness, not as extra constraints.
            selected = Counter(cols[j] for j in js if x >> j & 1)
            zero = (0,) * len(vectors[0])
            sums = {zero: 1}
            for v, w in zip(mult, vectors):
                nxt = Counter()
                for u, freq in sums.items():
                    for d in range(-selected[v], mult[v] - selected[v] + 1):
                        nxt[tuple(a + d * b for a, b in zip(u, w))] += freq
                sums = nxt
            if sums[zero] > 1:
                stage = 5
                break
            stage = 4
        limit = min(limit, stage)
    return limit


def canon(A, b):
    # Full minimization over column permutations with rows sorted freely.
    return min(
        tuple(sorted(sum(1 << p[j] for j in range(b) if x >> j & 1) for x in A))
        for p in permutations(range(b))
    )


def deck(A, b):
    return (
        sorted(canon(A[:i] + A[i + 1 :], b) for i in range(len(A))),
        sorted(
            canon(tuple((x & ((1 << j) - 1)) | ((x >> (j + 1)) << j) for x in A), b - 1)
            for j in range(b)
        ),
    )


def fallback(A, b):
    # Use the first row card. Exhaust every possible labeled reattachment.
    target = deck(A, b)
    matches = set()
    for js in combinations(range(b), A[0].bit_count()):
        M = A[1:] + (sum(1 << j for j in js),)
        if all(v.bit_count() >= 2 for v in transpose(M, b)) and deck(M, b) == target:
            matches.add(canon(M, b))
    assert matches == {A}
    print("full deck verified", A)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("rows", type=int, nargs="?", default=5)
    ap.add_argument("cols", type=int, nargs="?", default=5)
    args = ap.parse_args()
    a, b = args.rows, args.cols
    assert 2 <= b <= a
    totals = Counter()
    examples = {}
    for A in reps(a, b):
        stage = possible(A, b)
        if stage:
            stage = possible(transpose(A, b), a, stage)
        if stage == 5:
            fallback(A, b)
        totals[stage] += 1
        examples.setdefault(stage, A)
    print(f"{a} x {b}  total = {sum(totals.values())}")
    for i in range(6):
        print(i, totals[i], " ".join(f"{v:0{b}b}" for v in examples.get(i, ())))


if __name__ == "__main__":
    main()
