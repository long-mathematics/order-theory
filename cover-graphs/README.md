# Recognizing cover graphs with few independent cycle constraints

**Problem 6 · 8 December 2026 · Proposed parameterized characterization**

The original question asks which undirected graphs underlie Hasse diagrams.
For a finite simple graph the classical answer is an acyclic orientation with no
edge bypassed by a longer directed path. General recognition is NP-complete
([Nešetřil and Rödl](https://cmuc.karlin.mff.cuni.cz/pdf/cmuc9502/nesetril.pdf)).
We look for a structural parameter that makes recognition easier. The construction
below uses the same kind of cycle invariants as the classical literature on
[flow differences](https://doi.org/10.1137/0403047). Priority has not been established.

Fix a reference direction on each edge and write signed cycle vectors using
these directions. Let $r=m-n+c$ be the cycle rank, where $c$ counts components.
Let

$$
d=r-\operatorname{rank}_{\mathbb Q}\{C:C\text{ is a simple four-cycle}\}.
$$

**Result.** Recognition reduces to a polynomial-size mixed integer feasibility
problem with exactly $d$ integer variables. In particular it is polynomial
for fixed $d$, even with unbounded cycle rank. When $d=0$ the graph is a
cover graph exactly when it is bipartite.

## An integer criterion

Assign integers $w(u,v)$ to both traversals of each edge, with
$w(u,v)+w(v,u)=1$. Negative costs are allowed. Require that for every
oriented traversal of every simple cycle of length at least three,

$$
\sum_{uv\in C} w(u,v)\ge 2. \tag{1}
$$

An orientation gives costs zero along arrows and one against them. For
a Hasse orientation, each cycle has at least two arrows in each direction,
since zero or one in one direction gives a directed cycle or a bypass.
Conversely these are the only obstructions, since a bypass can be taken simple.
Reachability in such an orientation gives the required partial order.

To turn arbitrary feasible integer costs into an orientation, observe that
the two-arc walks that immediately return along one edge have cost one.
Thus there is no negative directed cycle. Add an auxiliary source with
a zero-cost arc to each vertex. Its shortest distances $h(v)$ are integers.
Replace each cost by $w(u,v)+h(u)-h(v)$. These costs are nonnegative
and still sum to one on opposite arcs. They are therefore zero and one.
All cycle sums are preserved, proving sufficiency.

## Removing integer variables

Changing costs by an integer potential leaves all cycle sums invariant.
Choose a spanning forest. Force the reference traversal of every forest
edge to cost zero, solving for the potential outwards from each root.
The remaining $r$ reference costs form a vector $z$ of integers. Every
cycle cost is now an affine function of $z$ with coefficients in
$\{0,1,-1\}$.

On a square, (1) in both directions forces equality to two. The rank of
these equations is $r-d$, because projection to the nonforest edges is
injective on the cycle space (a circulation supported on a forest vanishes).
They are rationally consistent by starting with all costs $1/2$ and
normalizing the forest over the rationals.

For an elementary algorithm, row-reduce and enumerate the $d$ free
coordinates. Each chord closes a simple fundamental cycle of length
$\ell\le n$. Traversing it along that chord gives cost $z_e+b_e$ where
$b_e$ counts backwards forest steps. Thus each free coordinate lies in

$$
2-b_e\le z_e\le \ell-2-b_e .
$$

Reject a nonintegral pivot, a negative cycle, or a resulting orientation
with a cycle or bypass. This takes at most $n^d$ polynomial-time trials.
Triangles can be rejected immediately. When $d=0$, the unique rational
solution comes from the half-cost assignment, so every cycle has cost
half its length. Integrality then excludes odd cycles. Conversely a
bipartite graph is oriented from one side to the other.

## A polynomial-size formulation

For each directed traversal $u\to v$ of edge $e$, introduce real
potentials $t^{uv}_x$ on the vertices. Require

$$
t^{uv}_v=0,\qquad t^{uv}_u\ge 2-w(u,v),\qquad
t^{uv}_b-t^{uv}_a\le w(a,b)\quad(ab\text{ traverses any edge other than }e).
$$

Summing along a return path from $v$ to $u$ yields (1). Conversely
under (1) use shortest distances from $v$ in the graph with $e$ deleted.
On other components obtain feasible potentials by adding a source as
before. If $u$ is unreachable, shift its component by a sufficiently
large constant. These constraints exclude two-step returns from the
cycle requirement and work also for bridges.

Finally write the square system as $Az=b$. By integer Smith or Hermite
reduction, either there is no integer solution or all solutions are
$z=z_0+Bt$ for an integer basis of the kernel and $t\in\mathbb Z^d$.
Using a lattice basis matters because free rational coordinates need
not produce integral pivots. The normal form can be computed in polynomial
bit complexity, and all the distance potentials are continuous variables.
This gives the claimed formulation via
[Lenstra, §5](https://pub.math.leidenuniv.nl/~lenstrahw/PUBLICATIONS/1983i/art.pdf).
It does not yield polynomial time for unrestricted graphs.

## Checks

[check.py](check.py) implements the elementary enumeration with exact rational
arithmetic, for graphs with distinct nonnegative integer labels. It also
tries vertex orders independently, rejecting an order when two earlier
neighbors of a vertex are already connected by a directed path. Every
acyclic orientation has such a topological ordering, so this tests all
possibilities. Both methods agree on all 1,253 NetworkX atlas graphs through
seven vertices, including the empty graph. All 173 triangle-free cases pass.
The square test also rejects the triangle-free 11-vertex Grötzsch graph,
which has $d=0$ and contains an odd cycle.

Run `python3 check.py` with NetworkX 3.7. The mixed integer formulation is
a proof of the dimension bound. It is not used by the reference program.

The [second pass](winding.md) gives a single test at rank one and a sharp family of examples.
