# A product theorem using chain separators

**Research note · 8 December 2026 · Proposed proof for review**

This extends the finite-height argument in the [main note](README.md).
The original product problem remains open here. We use ZFC and the
order-theoretic fixed point property (FPP) for all isotone self-maps.

**Theorem.** Let $P$ and $Q$ have FPP. Assume every finite-radius
comparability ball in $P$ has finite height, meaning a finite bound on
the number of strict steps in a chain, allowed to depend on the ball.
Suppose the comparability graph of $Q$ has a tree decomposition in which

* every bag has finite diameter measured in the full comparability graph,
  with no common bound required,
* the intersection of the two bags on each tree edge is a nonempty
  chain, possibly infinite.

Then $P\times Q$ has FPP. No local finiteness of the tree, the bags
or the orders is required.

In particular this applies to trees of bounded pieces joined at single
cut vertices, even if the entire graph has unbounded diameter. It includes
the case of a single bounded bag. The factor $P$ may have finite height
and arbitrary width, but even its height need not be globally bounded. The proof uses no compactness
condition on systems of inequalities and imposes no diameter bound on $P$.

By a tree decomposition we mean a tree $T$ with vertex sets $B_i$
indexed by its nodes, covering the vertices and edges of the graph, such
that the nodes containing any one vertex induce a connected subtree.
The graph distance $d$ counts edges between distinct comparable elements.
An FPP poset is connected in this graph, as shown in §4 of the main note.

## 1. Three consequences of FPP

We use the **directional lemma** of [§1](README.md). For an isotone
self-map $u$ of an FPP poset, $z\le u(z)$ gives a fixed point above
$z$, and $u(z)\le z$ gives one below. This is a special case of
[Niederle (2007), Lemma 3](https://doi.org/10.2478/s12175-007-0025-4).

**Completeness inside a maximal chain.** Every maximal chain $M$ of
an FPP poset $X$ is a complete linear order with endpoints. This does
not assert that its suprema are suprema in $X$.

To see this, partition $M$ into an initial segment $L$ and a final
segment $U$, allowing an empty side. We claim some $z\in X$ lies
above every element of $L$ and below every element of $U$. Otherwise
choose an increasing well-ordered cofinal sequence $(l_\alpha)$ in
$L$ and a decreasing ordinal-indexed coinitial sequence $(u_\beta)$
in $U$, using empty sequences on empty sides. Such a sequence is obtained
by successively choosing a point strictly beyond all previous choices
until they are cofinal, or dually coinitial. Define a self-map of $X$ by
sending $x$ to the first $l_\alpha$ with $l_\alpha\not\le x$ if one
exists, and otherwise to the first $u_\beta$ with $x\not\le u_\beta$.
At least one rule applies by the supposed gap. As $x$ increases, the
first index in the lower sequence can only increase until it ceases to
exist. On the upper rule the first index can only decrease. A switch
from the lower rule to the upper rule increases the value, and the
reverse switch is impossible. This map is isotone and fixed-point-free,
a contradiction.

Any interpolating $z$ is comparable to all of $M$ and so belongs to $M$
by maximality. The two end cuts give endpoints. For a subset of $M$,
take $U$ to be its upper bounds within $M$. If $L$ has a greatest
element and it is not an upper bound, some member of the subset lies
strictly above it and hence belongs to $U$, giving the least upper
bound. Otherwise an interpolating point must be in $U$, giving its
least element. This proves completeness, with infima by duality.
In particular every nonempty chain in $X$ has some upper and lower
bound in $X$, by extending it to a maximal chain.

**No isometric ray.** The comparability graph of an FPP poset cannot
contain a sequence $z_0,z_1,\ldots$ with $d(z_i,z_j)=|i-j|$.
Indeed, the edge directions along such a ray alternate by transitivity.
Dualize if necessary so $z_0<z_1$. Put $D_0=\downarrow z_0$ and
successively take the upward closure at odd steps and the downward
closure at even steps. These nested sets exhaust the connected graph.
For example, from each $D_i$ all neighbors are in $D_{i+1}$ because
$D_i$ is already closed in the other direction.

The first index of $z_i$ is exactly $i$. It is in $D_i$ by construction.
For $i\ge1$, membership in $D_{i-1}$ would give a walk of at most
$i$ steps from $z_0$ beginning downward and alternating, with equality
steps allowed. A shorter walk is impossible. At length $i$ its last
step has the same direction as $z_i$ to $z_{i+1}$, giving a shortcut
to $z_{i+1}$ by transitivity. Now let $r(x)$ be the first index of
$x$. For $x\le y$ the indices differ by at most one. If $r(y)=r(x)+1$,
then $r(x)$ is even because odd layers are upward closed. If
$r(x)=r(y)+1$, then $r(y)$ is even because even layers are downward
closed. Thus $x\mapsto z_{r(x)+2}$ is isotone. It has no fixed point,
since on the ray it shifts by two.

## 2. A local avoidance estimate

Suppose for contradiction that an isotone map
$F(x,t)=(f_t(x),G(x,t))$ on $P\times Q$ has no fixed point.
For $a\in P$ and any nonnegative integer $m$ define
$g_{a,m}(t)=G(f_t^m(a),t)$. It is isotone in both $a$ and $t$. For $b\in P$
and radius $r$ let $h(b,r)$ denote the maximum number of strict steps in
a chain in the closed ball of radius $r$ about $b$.

**First estimate.** If $b$ is fixed by $f_t$ and there is a path of
length at most $n$ from $a$ to $b$, then

$$
m\ge n\,h(b,n)\quad\Longrightarrow\quad g_{a,m}(t)\ne t.
$$

Indeed, assume equality of the two points and set $h=h(b,n)$.
At path length zero we have a product fixed point. Otherwise let $c$
be the next vertex of the path. For $a<c$ the map $g_{c,m}$ takes
$t$ to a point above $t$, so it has a fixed point $t'\ge t$. The
case $a>c$ gives $t'\le t$. In either case $b$ is comparable to
$f_{t'}(b)$, so its successive iterates form a chain, all within one
step of $b$. Thus $b'=f_{t'}^h(b)$ is fixed by $f_{t'}$. Apply
$f_{t'}^h$ to the path from $c$ to $b$, discarding repetitions.
This gives a path of length at most $n-1$ to $b'$ and

$$
g_{f_{t'}^h(c),m-h}(t')=g_{c,m}(t')=t'.
$$

Repeat using the same $h$. After $i$ steps the fixed endpoint is at
distance at most $i$ from the original $b$. Before each update $i<n$,
so its chain stays in the original ball of radius $n$. There
is enough exponent for every step, and the path shortens to length
zero. This is a contradiction.

**Second estimate.** Under the same path hypothesis,

$$
m\ge(n+1)\,h(b,n+2)\quad\Longrightarrow\quad
g_{a,m}(t)\text{ is incomparable to }t.
$$

Otherwise the directional lemma gives a comparable fixed point $t'$
of $g_{a,m}$. Since $f_{t'}(b)$ is comparable to $b$, the directional
lemma in $P$ gives a fixed point $b'$ of $f_{t'}$ within one step of
$b$. The starting path extends to one of length at most $n+1$ ending at
$b'$. Since $h(b',n+1)\le h(b,n+2)$, the first estimate applied to this
extended path gives a contradiction.

**Consequences for a chain $S\subseteq Q$.** For $t\in S$ and
$b\in\operatorname{Fix}(f_t)$, the point $G(b,t)$ is incomparable
to $t$, by taking $a=b$ and sufficiently large $m$. In particular it is
outside $S$. All such outputs, for every $t,b$, lie in one connected
component of the graph with $S$ deleted. Under the bound of the second
estimate, $g_{a,m}(t)$ lies in that same component.

Indeed, on the path of length at most $n$ from $a$ to $b$, the second
estimate works with the same $m$ for every remaining subpath to $b$.
The images $g_{c,m}(t)$ along the path therefore avoid $S$ and form a
walk to the output at $b$. To compare two different fixed points of
the same slice, use a path between them and take $m$ sufficiently large.
For two different parameters in $S$, transport a fixed point of the
first slice to a comparable fixed point of the second using the
directional lemma. The corresponding outputs are comparable. This
establishes all the claims.

## 3. Orienting the decomposition tree

Deleting a tree edge $ij$ separates its bag unions into two sides with
intersection exactly $S=B_i\cap B_j$. Outside $S$ no graph edge runs
between the sides. Both facts follow from the connected occurrence
subtrees and edge coverage. Direct $ij$ toward the side containing the
component identified for $S$ in §2.

Every node has an outgoing edge. Suppose instead that all edges at a
node point toward its bag $B$. Pick $t_0\in B$, $a$ fixed by $f_{t_0}$
and let $d$ be the diameter of $B$. Along a path in $Q$ of length at
most $d$ from $t_0$ to any $t\in B$, transport $a$ one step at a time
by the directional lemma. This gives a fixed point $b$ of $f_t$ with
$d_P(a,b)\le d$. The ball of radius $d+2$ about $b$ lies in the ball
of radius $2d+2$ about $a$. Thus $m=(d+1)h(a,2d+2)$ works in the
second estimate simultaneously throughout $B$. In particular
$g=g_{a,m}$ has no fixed point on $B$.
For each incident edge, let $W$ be the union of bags on its far
side minus its separator $S$. By §2 all $g(S)$ are on the near side
outside $S$.

The sets $W$ partition $Q\setminus B$. There are no comparisons
between different such sets, and comparisons between $W$ and $B$ must
meet $S$. Extend the chain $g(S)$ to a maximal chain $M$ in $Q$.
It misses $W$ entirely because no member of $W$ is comparable to even
one point of the nonempty set $g(S)$. For $x\in W$ assign the value

$$
\sup_M\{g(s):s\in S,\ s\le x\},
$$

using the least point of $M$ for an empty set. This is isotone on $W$
and preserves comparisons with every $s\in S$. Indeed, $s\le x$
includes $g(s)$ in the set, and $x\le s$ makes $g(s)$ an upper bound.
These assignments together with $g$ on $B$ give a fixed-point-free
isotone self-map of $Q$, a contradiction. If the tree has one node,
the map on $B$ alone is already a contradiction.

## 4. Why an infinite directed ray is impossible

Following outgoing edges gives an infinite ray of nodes, since a tree
has no cycles and the edge just used cannot point back. Write $S_i$
for its successive separators and call the forward side of each edge
its tail. Every output associated to $S_i$ in §2 lies strictly on
the tail side, outside $S_i$.

Each fixed vertex $t$ of the graph belongs to the strict backward side
of all sufficiently late edges. To prove this, choose a bag containing
$t$. This bag lies backward eventually since its distance from the
initial node is finite. If $t$ also occurred in infinitely many late
separators, choose one $b$ fixed by $f_t$. The single point $G(b,t)$
would have to belong strictly to the tail side of all those edges,
impossible since it too occurs in some fixed bag.

For every fixed $j$, all sufficiently late $S_i$ miss $S_j$. Choose
$t\in S_j$ and $b$ fixed by $f_t$. The point $G(b,t)$ is eventually
strictly backward by the previous paragraph. If $s\in S_i\cap S_j$,
then $s$ is comparable to $t$. Transport $b$ to a comparable fixed
point $b'$ of $f_s$. The output $G(b',s)$ would be strictly forward
across edge $i$ and comparable to $G(b,t)$, contradicting separation.
Consequently a subsequence of pairwise disjoint separators can be
chosen recursively. Thin it further by taking every third separator,
so there is an unused disjoint separator between successive chosen ones.
Relabel the chosen separators $C_1,C_2,\ldots$ in their original order.

Choose an origin $o$ in the first bag of the ray and omit sufficiently
many initial separators so $o$ is strictly backward of all $C_i$.
For each $n$ choose a vertex strictly forward of $C_n$ and a shortest
path to it from $o$. This path must visit $C_1,\ldots,C_n$ in order
of first visits. Indeed, a later disjoint separator is strictly forward
of each earlier one, by the connected occurrence subtrees. The same
applies to the unused separators. Thus the chosen visits are internal
vertices and no two chosen visits are adjacent along the path.

For each $C_i$ fix one upper and one lower bound in $Q$, available
by §1. A shortest path alternates up and down. Replace its first visit
to $C_i$ by the fixed upper bound if this visit is a peak, or by the
fixed lower bound if it is a valley. These simultaneous changes preserve
each comparison with adjacent vertices, since no two changed vertices
are adjacent. The resulting walk is still shortest. Any collapse or
shortcut would shorten the original distance between its unchanged
endpoints. In particular, the replacement points need not lie in the
separators.

There are now only two possible replacement points per chosen separator.
Successively pass to infinite subsequences of paths stabilizing the first
replacement point, then the second, and so on. Call the successive
values $v_1,v_2,\ldots$. Every finite prefix occurs in order on a
shortest path from $o$. Therefore the distances from $o$ strictly increase
and

$$
d_Q(o,v_j)=d_Q(o,v_i)+d_Q(v_i,v_j)\quad(i<j).
$$

Concatenating shortest paths from $o$ to $v_1$ and between successive
$v_i$ gives an isometric ray, contrary to §1. This finishes the proof.

## 5. Non-chain intersections on a rayless tree

If the decomposition tree has **no one-way infinite simple path**, each
intersection $S$ may instead be either a chain or a complete lattice in
its induced order. Other hypotheses are unchanged. The following argument
also works on a tree with rays if every ray eventually has only chain
intersections.

For a complete lattice intersection use its least point $s_0$. At this
single parameter all $G(b,s_0)$ with $b$ fixed by $f_{s_0}$ are outside
$S$, since they are incomparable to $s_0$. The paths at constant
parameter $s_0$ in §2 also stay outside $S$, for the same reason.
Orient the edge using this component of the graph minus $S$. At a
hypothetical node with only incoming edges, choose $g$ as in §3.
The point $g(s_0)$ is then strictly on the near side. Every $g(s)$
with $s\in S$ is comparable to $g(s_0)$, so $g(S)$ misses the far
exterior $W$, though it may meet $S$.

On this exterior use the map

$$
x\longmapsto g\!\left(\sup_S\{s\in S:s\le x\}\right).
$$

The inner map is isotone on $W\cup S$, fixes $S$, and has values in $S$,
including when the set is empty. Hence this extension agrees with $g$ on
the intersection, and cannot fix any point in $W$. The gluing argument
works unchanged, using §3 for chain intersections. Thus every node must
have an outgoing edge. This is impossible on a rayless tree. If every
ray eventually has only chain intersections, discard the initial segment
of the resulting directed ray and apply §4.

## Remaining obstruction

With one factor of finite height on each ball, a counterexample requires the
other factor to admit **no** such decomposition. The proof does not
give a decomposition of an arbitrary FPP poset. In particular it does
not treat an unbounded graph with no separating chain and no other
available product criterion.
