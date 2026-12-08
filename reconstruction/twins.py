"""Examples for twins.md. Python 3.10+, standard library only."""
from collections import Counter
from itertools import product


def autos(Q, n):
    """Enumerate order automorphisms, using directed degrees for pruning."""
    parts = {}
    for i in range(n):
        key = (sum(a == i for a,b in Q), sum(b == i for a,b in Q))
        parts.setdefault(key, []).append(i)
    candidates = {i:block for block in parts.values() for i in block}
    A = []
    def visit(g):
        if len(g)==n:
            A.append(tuple(g[i] for i in range(n)))
            return
        def options(i):
            return [j for j in candidates[i] if j not in g.values()
                    and all(((i,a) in Q)==((j,b) in Q)
                            and ((a,i) in Q)==((b,j) in Q) for a,b in g.items())]
        _,i,opts=min((len(js),i,js) for i in range(n) if i not in g
                      for js in [options(i)])
        for j in opts:
            visit({**g,i:j})
    visit({})
    return A


def validate(Q, n):
    assert all(i != j for i,j in Q)
    assert all((i,l) in Q for i,j in Q for k,l in Q if j == k)
    assert len({tuple(int((i,j) in Q)-int((j,i) in Q)
                      for j in range(n)) for i in range(n)}) == n


def canon(w,G):
    return min(tuple(w[i] for i in g) for g in G)


def retained(w,G):
    return Counter(canon(w[:i]+(a-1,)+w[i+1:],G)
                   for i,a in enumerate(w) if a>1 for _ in range(a))


def walks(Q,w,exponents):
    """Homomorphism count of a spine with extra leaves at successive vertices."""
    n = len(w)
    neighbors = [[j for j in range(n) if (i,j) in Q or (j,i) in Q]
                 for i in range(n)]
    d = [sum(w[j] for j in row) for row in neighbors]
    v = [1]*n
    for r in exponents:
        z = [v[i]*w[i]*d[i]**r for i in range(n)]
        v = [sum(z[j] for j in row) for row in neighbors]
    return sum(z)


def pair_chain(d, signed=False):
    # Chain of matched pairs, with complete comparisons two or more levels apart.
    Q = {(i,j) for i in range(2*d+2) for j in range(2*d+2)
         if j//2 - i//2 >= 2 or
         (j//2 - i//2 == 1 and (i^j)&1 == int(signed and i//2==0))}
    validate(Q,2*d+2)
    G = autos(Q,2*d+2)
    assert len(G)==2
    u = (2,1)+(1,)*(2*d-2)+(2,1)
    v = u[:-2]+(1,2)
    assert retained(u,G)==retained(v,G) and canon(u,G)!=canon(v,G)
    for r in range(1,d+1):
        gap = walks(Q,u,[0]*(r+1)) - walks(Q,v,[0]*(r+1))
        assert gap == (0 if r<d else (-2 if signed else 2))


def cancellation(d):
    # Two matching paths of equal length and opposite product between active pairs.
    # Alternating levels make the order transitive without extra comparabilities.
    h = 2*d
    Q = set()
    for j in range(h):
        k = (j+1)%h
        for b in (0,1):
            u,v = 2*j+b,2*k+(b^(j==h-1))
            Q.add((u,v) if j%2==0 else (v,u))
    # Distinct numbers of lower or upper neighbors by whole-orbit decorations.
    # Use three singleton tags to distinguish the endpoints and the two paths.
    for k,i in enumerate([0,d,1]):
        for b in (0,1):
            x,y = 2*i+b,2*h+k
            Q.add((x,y) if i%2==0 else (y,x))
    # Also join the tag at 0 to the opposite-side tag at 1.
    Q.add((2*h+2,2*h))
    n = 2*h+3
    validate(Q,n)
    G = autos(Q,n)
    assert len(G)==2, G
    u = tuple(1+int(i in (0,2*d)) for i in range(n))
    v = tuple(1+int(i in (0,2*d+1)) for i in range(n))
    assert retained(u,G)==retained(v,G) and canon(u,G)!=canon(v,G)
    assert all(walks(Q,u,[0]*r)==walks(Q,v,[0]*r) for r in range(1,d+4))
    r = [3] if d==2 else [2]+[0]*(d-3)+[1]
    first,second = walks(Q,u,r),walks(Q,v,r)
    assert first != second
    print('opposite paths',d,'exponents',r,'counts',first,second)


def cyclic():
    # Bottom x_i, middle y_i, top z_i. Every automorphism adds a constant mod 3.
    Q = set()
    for i in range(3):
        Q.update([(i,i+3),(i+3,i+6),(i,i+6),(i,6+(i+1)%3)])
    validate(Q,9)
    G=autos(Q,9)
    assert len(G)==3
    u=(1,2,3)+(1,)*6
    v=(1,3,2)+(1,)*6
    assert retained(u,G)==retained(v,G) and canon(u,G)!=canon(v,G)
    # A directed two-center tree counts y<z with one incoming leaf at y
    # and two at z. Additional vertices may map to the same image.
    def tree(w):
        d=[sum(w[a] for a,b in Q if b==i) for i in range(len(w))]
        return sum(w[i]*w[j]*d[i]*d[j]**2 for i,j in Q)
    assert tree(u)!=tree(v)
    print('cyclic action, directed tree counts',tree(u),tree(v))


def multiplicity():
    # Exercise the group-action argument independently of order realizability.
    count = conflicts = 0
    for m in range(2,7):
        groups = [[tuple((i+j)%m for i in range(m)) for j in range(m)],
                  [tuple((sign*i+j)%m for i in range(m))
                   for j in range(m) for sign in (1,-1)]]
        if m%2 == 0:
            groups.append([tuple(i ^ bits[i//2] for i in range(m))
                           for bits in product(range(2), repeat=m//2)
                           if sum(bits)%2==0])
        for G in groups:
            seen = set()
            orbits = set(tuple(sorted({g[i] for g in G})) for i in range(m))
            for w in product(range(1,5), repeat=m):
                if sum(w)<m+2 or w!=canon(w,G):
                    continue
                count += 1
                D = retained(w,G)
                # Reconstruct all weight counts from retained card multiplicities.
                L = sum(D.values())
                a = Counter({1:sum(w)-L})
                for j in range(1,5):
                    t = sum(card.count(j)*b for card,b in D.items())
                    a[j+1],rem=divmod(t-(L-j*(j>=2))*a[j],j+1)
                    assert not rem
                assert a == Counter(w)
                key = tuple(sorted(D.items()))
                if key in seen:
                    conflicts += 1
                    for O in orbits:
                        b = Counter(w[i] for i in O)
                        assert all(b[j]>=b[j+1] for j in range(1,4))
                seen.add(key)
    print('group-action cases',count,'repeated retained decks',conflicts)


if __name__=='__main__':
    multiplicity()
    for d in range(1,9):
        pair_chain(d)
        pair_chain(d,True)
    print('matched chains, lengths 1 through 8 passed for both signs')
    cyclic()
    for d in [2,3,4]:
        cancellation(d)
