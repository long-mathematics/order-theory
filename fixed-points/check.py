"""Witness supports on small skeletons, checked against actual endomorphisms."""

from itertools import product


def orders(n):
    # For a natural labelling the strict successors of a new bottom point
    # form an upset of the old order. Each strict order is generated once.
    if n == 0:
        yield ()
        return
    for q in orders(n - 1):
        for s in range(1 << (n - 1)):
            if all(not (s >> i & 1) or (row & ~s) == 0 for i, row in enumerate(q)):
                yield (s << 1,) + tuple(x << 1 for x in q)


def lt(q, i, j):
    return (q[i] >> j) & 1


def signatures(q, blocks):
    # Independent search for isotone maps of the actual inflated poset.
    b = [i for i, size in enumerate(blocks) for _ in range(size)]
    size = len(b)
    prev = [[j for j in range(i) if lt(q, b[j], b[i])] for i in range(size)]
    image = []
    found = set()

    def walk(i, support):
        if i == size:
            found.add(support)
            return
        for y in range(size):
            if y == i:
                continue
            if all(image[j] == y or lt(q, b[image[j]], b[y]) for j in prev[i]):
                image.append(y)
                walk(i + 1, support if b[i] == b[y] else support & ~(1 << b[i]))
                image.pop()

    walk(0, (1 << len(q)) - 1)
    return found


def masks(q):
    n = len(q)
    dom = [
        [j for j in range(n) if not lt(q, i, j) and not lt(q, j, i)] for i in range(n)
    ]
    covers = [
        (i, j)
        for i in range(n)
        for j in range(i + 1, n)
        if lt(q, i, j) and not any(lt(q, i, k) and lt(q, k, j) for k in range(i + 1, j))
    ]
    return {
        sum(1 << i for i, x in enumerate(h) if i == x)
        for h in product(*dom)
        if all(h[i] == h[j] or lt(q, h[i], h[j]) for i, j in covers)
    }


if __name__ == "__main__":
    skeletons = inflations = 0
    for n in range(1, 6):
        for q in orders(n):
            types = masks(q)
            skeletons += 1
            for bad in range(1 << n):
                if n + bad.bit_count() > 6:
                    continue
                blocks = [1 + ((bad >> i) & 1) for i in range(n)]
                assert {s for s in types if not s & ~bad} == signatures(q, blocks)
                inflations += 1
    print(
        skeletons,
        "naturally labelled skeletons,",
        inflations,
        "inflations, all supports agree",
    )
