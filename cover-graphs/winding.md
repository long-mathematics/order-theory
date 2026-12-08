# A single winding test and a sharp family of examples

**Problem 6 · Second pass · 8 December 2026**

We give an orientation-free criterion for a finite simple graph to be a cover
graph. When the rational cycle space modulo squares has dimension one,
the criterion requires testing at most one specified assignment. In that
case even triangle-freeness and a consistent parity assignment together
can fail to suffice. The examples below give an exact threshold.

## Cycle criterion

Fix reference orientations. Let $Z$ be the lattice of integer circulations,
$V$ the rational span of all signed four-cycles and $H=Z/(Z\cap V)$.
Thus $H$ is free abelian of rank $d$ from the [first note](README.md).
Taking the intersection with the rational span removes possible torsion.
Write $[C]$ for the image of a cycle with a chosen traversal.

**Criterion.** A Hasse orientation exists exactly when there is a
homomorphism $f:H\to\mathbb Z$ such that for every simple cycle $C$

$$
f([C])\equiv |C|\pmod 2,\qquad |f([C])|\le |C|-4.
$$

Indeed, the integer costs of the first note give antisymmetric increments
$s(u,v)=2w(u,v)-1$. Their sum on a cycle is twice its traversal cost
minus its length, so the two conditions follow. This functional kills
every square and hence its saturated span.

Conversely use fundamental cycles of a spanning forest as an integral
basis of $Z$. Assign increment 1 on the reference direction of each
forest edge. Each chord closes a fundamental cycle traversed in the
chord direction. Choose its increment to make the cycle sum equal to the
prescribed value. It is odd by parity. Extend antisymmetrically. Then
$w=(1+s)/2$ is an integer assignment satisfying the first note, which
turns it into an orientation by shortest paths.

**Rank one.** Bipartite graphs always pass. Otherwise obtain a primitive
functional $\lambda$ killing the squares by solving their homogeneous
equations in fundamental-cycle coordinates, clearing denominators and
dividing by the gcd. Every candidate is $t\lambda$ for some integer $t$.
An odd cycle requires $t$ odd. Hence the parity test need only be made for
$\lambda$, and only on the fundamental cycles, since the sum of signed
edge coefficients modulo two is linear. Among the odd multiples,
$\lambda$ minimizes the absolute value on *every* cycle simultaneously.
Thus it suffices to try $\lambda$ alone. Construct costs as above and
run the shortest-path and Hasse checks once. A negative cycle or a failed
orientation check rules out that assignment, since reweighting preserves
every cycle sum. This uses polynomial time with no enumeration of long
cycles or trial integer values.

## A family with arbitrarily large winding

For odd $m\ge5$ start with a cycle $A$ of length $m$. Repeat the following
step $r\ge0$ times. Add cycles $B$ of length $3m$ and $C$ of length $m$,
with vertices indexed cyclically from zero. Add the edges

$$
a_{i\bmod m} b_i\quad(0\le i<3m),\qquad
b_{3j}c_j,\ b_{3j+2}c_j\quad(0\le j<m).
$$

Use $C$ as the next $A$. Call the graph $G(m,r)$.

**Theorem.** These graphs are triangle-free, have $d=1$, and admit a
primitive functional with the required parity. Moreover

$$
G(m,r)\text{ is a cover graph}\quad\Longleftrightarrow\quad m\ge 3^r+4.
$$

**Squares.** Each step adds $4m$ vertices and $9m$ edges, raising cycle
rank by $5m$. There are exactly the following squares per step.

* Each successive pair on $B$ gives one square with its projections on $A$.
* Each $c_j$ makes one with the path $b_{3j},b_{3j+1},b_{3j+2}$.
* Each edge $c_jc_{j+1}$ makes one with $b_{3j+2}b_{3j+3}$.

Indeed, between consecutive rings each $B$ vertex has a single neighbor
on $A$ and at most one on $C$. Two spokes with a common end on $A$ are
spaced by at least five on $B$, and two at $C$ are spaced by two. This
also excludes triangles. A square meeting three rings would need two
vertices in the middle ring sharing a neighbor on each side. For a middle
$B$ this would require both equal residues modulo $m$ and separation two,
and for a middle $C$ it violates uniqueness of its neighbor's projection.
The listed squares are independent. Eliminate steps in reverse order,
first using the new $C$ edges, then its spokes, then the $B$ edges.
Consequently $d=1$.

**Winding.** Start with increment 1 along $A$. In step $t+1$ put
$k=3^t$. Use $k$ around $B$, zero from $A$ to $B$, $k$ from $b_{3j}$
to $c_j$, $-k$ from $b_{3j+2}$ to $c_j$, and $3k$ around $C$.
All three types of squares have sum zero. Since their number equals
cycle rank minus one, integrality can also be checked directly as follows.
Modulo $m$ the increments are vertex differences. Starting from residues
$i$ on the initial ring, if the residues on $A$ are $z+ki$, use $z+ki$
on $B$ and $z+k(3j+1)$ on $C$. Divide cycle sums by $m$ to get
$\lambda$. Its value on the first ring is 1, so it is primitive. The
zero-increment spokes at each interface constitute a cut, crossed evenly
by every cycle. All other increments and $m$ are odd. This gives parity.

The last ring has winding $K=3^r$, proving necessity. For sufficiency
suppose $m\ge K+4$. The last ring passes directly. Any other simple
cycle uses at least three edges outside that ring. Indeed a path leaving
and reentering it at different vertices needs at least three edges since
no vertex outside the ring is adjacent to two of its vertices. A cycle
without ring edges has length at least four. For $r=0$ there is nothing
further to check. Otherwise all outside edges have absolute increment
at most $K/3$. If $s_e$ are the displayed increments, we get

$$
|C'|-|\lambda(C')|\ \ge\ \sum_{e\in C'} (1-|s_e|/m)
\ \ge\ 3(1-K/(3m))>2.
$$

By parity the left hand side is even, hence at least four. This proves
sufficiency.

[The check](winding.py) compares the theorem with the independent
enumeration from the first note on 20 graphs, including $G(29,3)$ and
$G(31,3)$ on opposite sides of the threshold. Run `python3 -B winding.py`
with NetworkX. The proof covers all parameters.

## Infinite graphs

The cycle criterion also has a direct extension to arbitrary simple
graphs in ZFC. Use only finite-support circulations and finite simple
cycles. Necessity is unchanged. For sufficiency restrict the given
functional to each finite subgraph. It vanishes on the saturated span of
that subgraph's squares, so the finite proof supplies an orientation
there. In the compact product of the two choices on each edge, impose
the closed condition of at least two edges each way on every finite
simple cycle. Each finite collection is witnessed on the finite union
of those cycles. A simultaneous orientation therefore exists. Finite
directed paths define its reachability order. Every edge is a cover by
the cycle condition, and every comparison needing a path of length
greater than one has an intermediate point. This proves the infinite
version without assuming local finiteness.
