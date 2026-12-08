"""A connected example defeating the pooled integer test in both directions."""

from itertools import combinations

from check import possible, profiles, transpose


# U1 = 0..3, U2 = 4..9, V = 10..17, W = 18..21.
def make():
    edges = [(0, 1), (2, 4), (3, 5), (6, 7), (8, 9)]
    for i in range(4):
        edges.extend([(i, 10 + i), (i, 18 + i), (10 + i, 4 + i)])
    for i, (a, b) in enumerate([(4, 8), (5, 9), (6, 8), (7, 9)]):
        edges.extend([(14 + i, a), (14 + i, b)])
    edges += [(10, 11), (12, 13), (14, 15), (16, 17), (18, 19), (20, 21)]
    for i in range(8):
        edges.append((10 + i, 18 + i % 4))
    A = [0] * 22
    for i, j in edges:
        A[i] |= 1 << j
        A[j] |= 1 << i
    return tuple(A)


def signatures(A):
    B = profiles(A, 22)
    return sorted(tuple(sorted(t for j, t in enumerate(B) if a >> j & 1)) for a in A)


def reattach(A):
    # Delete row 0. Compare every possible choice for its three neighbors.
    B = sorted(profiles(A, 22))
    S = signatures(A)
    old = []
    strong = []
    for cols in combinations(range(22), 3):
        row = sum(1 << j for j in cols)
        candidate = A[1:] + (row,)
        if sorted(profiles(candidate, 22)) == B:
            old.append(row)
            if signatures(candidate) == S:
                strong.append(row)
    assert len(old) == 10 and strong == [A[0]]
    return len(old), len(strong)


if __name__ == "__main__":
    A = make()
    assert A == transpose(A, 22)
    assert [x.bit_count() for x in A] == [3] * 10 + [4] * 12
    # Follow all two-edge walks on the row side of the incidence graph.
    R = {0}
    while True:
        T = R | {j for j, y in enumerate(A) if any(y & A[i] for i in R)}
        if T == R:
            break
        R = T
    assert len(R) == 22
    stage = possible(A, 22)
    assert stage == 5
    print("stage", stage)
    print("extensions preserving B, then S:", reattach(A))
