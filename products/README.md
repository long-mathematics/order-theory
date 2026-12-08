# Fixed points on products of ordered sets

**Research note · 8 December 2026 · Proof proposed for review**

The unrestricted product question in [Rival's 1984 list](https://doi.org/10.1007/BF00396277)
remains unresolved here. We prove a sufficient condition on one factor and
deduce a negative answer to **Open Question 8.10** in
[Schröder's 2012 survey, p. 543](https://doi.org/10.1007/s40065-012-0049-7).
The argument is in ZFC. No claim of priority is intended.

A poset has the **fixed point property** (FPP) if every isotone self-map
has a fixed point. Give products the coordinatewise order. All posets in
the argument are nonempty.

**Theorem.** Suppose that $P$ and $Q$ have FPP. Assume that $P$ satisfies
the following compactness condition.

> **(C)** Every set of inequalities $u\le v$ between variables and
> constants from $P$ admits a simultaneous solution in $P$ if every
> finite subset does. The set of variables can have arbitrary cardinality.

Then $P\times Q$ has FPP. In particular, this holds if $P$ admits a compact
Hausdorff topology for which its order relation is closed in $P\times P$.
The self-maps need **no continuity** in that topology.

For the topological implication, the space of all assignments is a
compact product by Tychonoff's theorem. Each inequality cuts out a closed
subset, so the finite intersection property applies.

**A local test for (C).** More generally it suffices to have a Hausdorff
topology with closed order in which every closed ball of finite radius
in the comparability graph is compact. Indeed, form a graph whose
vertices are variables and named constants and whose edges are the
required inequalities, ignoring their directions. Components with no
constants admit a constant assignment. In each other component choose a
root constant. Restrict each variable to the compact ball about that
constant of radius its graph distance from the root in the constraint
graph. These restrictions preserve finite satisfiability. For a finite
list of inequalities, also impose the inequalities on one shortest path
to the root from each variable appearing in the list. A solution of that
finite enlargement puts the required variables in their prescribed
balls, since comparable points are at distance at most one. Remaining
variables may take the root value. Compactness of the product of these
balls and closedness of the inequalities give the required assignment.
This test uses a single topology throughout, so comparisons between
different balls are closed.

**Application to powers.** Suppose $A,B$ are finite posets and
$A^{\mathbb N}$ and $B^{\mathbb N}$ each have FPP. Their product has
FPP, answering Schröder's question in the negative. Indeed, give $A$
the discrete topology. The order on the compact space $A^{\mathbb N}$
is the intersection of its closed coordinatewise order conditions.
In fact, the first factor can be *any* product of finite posets that
itself has FPP, and the second can be an arbitrary FPP poset. This
does not establish FPP of an infinite product from FPP of its individual
coordinates.

## Further reductions

* [Chain separators](chain-separators.md) gives a separate proof for
  products where one factor has finite height on each finite-radius
  ball and the other has a tree decomposition into individually bounded
  bags with chain intersections. Both diameters may be unbounded.
* [A restriction of any counterexample](normal-form.md) shows that the
  general question reduces to finding one point comparable with its
  image, by restricting to a suitable invariant product of FPP subposets.

## 1. Moving a fixed point in one direction

We use the following special case of
[Niederle (2007), Lemma 3](https://doi.org/10.2478/s12175-007-0025-4).
If $g:Q\to Q$ is isotone and $y\le g(y)$, there is a fixed point of $g$
above $y$. The reverse inequality gives the dual conclusion.

For completeness, take $y_i=g^i(y)$ for integers $i\ge 0$. If this
increasing sequence stabilizes we are done. Otherwise let $U$ consist
of its upper bounds, and define a self-map of $Q$ by using $g$ on $U$
and sending $t\notin U$ to $y_i$ for the first $i$ with $y_i\not\le t$.
The first failing index is nondecreasing on the complement of $U$.
Also $g(U)\subseteq U$, so comparisons into $U$ are preserved. The map
is isotone and cannot fix a point outside $U$. FPP supplies the required
fixed point in $U$. This proof works even without assuming that $Q$ has
suprema of chains.

## 2. Simultaneous iteration

Fix an arbitrary isotone map $F:P\times Q\to P\times Q$ and write

$$
F(x,y)=(f_y(x),G(x,y)).
$$

We construct an isotone map $H:P\times Q\to P$, writing $H_y(x)=H(x,y)$,
such that

* $H_y(x)=x$ if $f_y(x)=x$,
* $H_y(x)$ is fixed by $f_y$ whenever $x$ and $f_y(x)$ are comparable.

The difficulty is to keep **joint** isotonicity at limit stages, even
on starts whose orbits have no comparable terms.

First, (C) gives a supremum for every nonempty chain $D\subseteq P$.
Require $d\le z$ for all $d\in D$ and $z\le b$ for every upper bound
$b$ of $D$. Every finite subsystem is satisfied by a sufficiently large
member of $D$. A solution is the supremum. Infima follow by duality.

Choose an infinite cardinal $\kappa>|P|$ and regard it as an ordinal.
Build jointly isotone maps $T_\alpha:P\times Q\to P$ through stage
$\kappa$. Set

$$
T_0(x,y)=x,\qquad T_{\alpha+1}(x,y)=f_y(T_\alpha(x,y)).
$$

At a nonzero limit $\lambda$, take one variable $z_s$ for each
$s=(x,y)\in P\times Q$. Impose all comparisons $z_s\le z_t$ for
$s\le t$. Impose also the following inequalities for each $s$ and
constant $a\in P$.

* If $a\le T_\alpha(s)$ eventually below $\lambda$, impose $a\le z_s$.
* If $T_\alpha(s)\le a$ eventually below $\lambda$, impose $z_s\le a$.

Here “eventually” means on a final segment of the ordinals below
$\lambda$. Any finite list of constraints holds for a single sufficiently
late $T_\alpha$ with $\alpha<\lambda$. Use (C) and put $T_\lambda(s)=z_s$
for a simultaneous solution.

When $x\le f_y(x)$, the values at $s$ form a nondecreasing transfinite
sequence. At a limit the indicated constraints force its supremum,
since every earlier value is an eventual lower bound and every upper
bound is an eventual upper bound. Applying $f_y$ to the supremum
dominates all earlier successors, hence dominates the supremum itself.
This proves the induction across the limit without commuting $f_y$ with
a supremum. For $x\ge f_y(x)$ the dual argument gives a nonincreasing
sequence. Once either sequence is constant at a successor step it stays
constant, including at limits. It must have such a step before $\kappa$,
since otherwise the values before $\kappa$ would be pairwise distinct.
Thus $H=T_\kappa$ has the asserted properties.

## 3. A sequence of compatible maps

[Niederle's Theorem 4](https://doi.org/10.2478/s12175-007-0025-4)
uses an isotone family of idempotents in a shortest-path argument.
The $H_y$ above need not be idempotent. In their place construct jointly
isotone maps $R_j:P\times Q\to P$ for all integers $j\ge 0$ satisfying

$$
R_j(x,y)=R_{j+1}(H_y(x),y),\qquad
R_j(b,y)=b\quad\text{if }f_y(b)=b. \tag{1}
$$

This is a system of the form (C). Use a variable for every triple
$(j,x,y)$ and include the inequalities for isotonicity at each level.
Each equality stands for two inequalities. Crucially, **$H$ has already
been chosen**, so the right side of the first equation is a variable
with a known index. No variable serves as an argument of an unknown map.

For any finite subsystem take $N$ at least the largest index occurring
on either side. At levels up to $N$ assign $R_j(x,y)=H_y^{N-j}(x)$,
using the identity at exponent zero. Each fixed finite iterate is
jointly isotone, and the equations hold because $H_y$ fixes every fixed
point of $f_y$. Higher unused levels can be arbitrary. Now apply (C).

## 4. Descent along a shortest path

The comparability graph of $P$ is connected. Otherwise choose two
components, map the first constantly into the second and send everything
else to a selected point of the first. This gives a fixed-point-free
isotone map.

Consider all triples $(j,a,y)$ with

$$
G(R_j(a,y),y)=y.
$$

They exist for every fixed $j,a$ by FPP of $Q$ and joint isotonicity.
For any such triple, $f_y$ has a fixed point by FPP of $P$. Among all
these triples and all paths from $a$ to such a fixed point choose one
of minimum length $n$, denoted $a=a_0,a_1,\ldots,a_n=b$.

If $n=0$, equation (1) gives $R_j(a,y)=a$, so $F(a,y)=(a,y)$.
Otherwise suppose first that $a_0<a_1$. The isotone self-map

$$
g(t)=G(R_j(a_1,t),t)
$$

satisfies $g(y)\ge y$. Section 1 gives a fixed point $y'\ge y$.
Since $f_{y'}(b)\ge f_y(b)=b$, Section 2 gives a fixed point
$H_{y'}(b)$ of $f_{y'}$. Equation (1) now gives

$$
G(R_{j+1}(H_{y'}(a_1),y'),y')=G(R_j(a_1,y'),y')=y'.
$$

The images of $a_1,\ldots,a_n$ under $H_{y'}$ form a walk of length
at most $n-1$ from this new starting point to $H_{y'}(b)$, after
discarding repetitions. This contradicts minimality. If $a_0>a_1$,
use the dual of Section 1 to get $y'\le y$, whence $f_{y'}(b)\le b$.
The same equation and walk give the contradiction. This proves the theorem.

## 5. Scope and obstructions

The proof gives a specific necessary condition on any counterexample.
**Both factors must fail (C).** Failure of (C) is possible even for a
poset with FPP and finite height. Take a bottom element, points $a_i$
for $i\in\mathbb N$ above it, and pairwise incomparable maximal points
$b_S$ for nonempty finite $S\subseteq\mathbb N$. Put $a_i<b_S$ just
when $i\in S$. Iterating any isotone self-map from the bottom stabilizes,
yet the constraints $a_i\le z$ are finitely solvable and jointly
impossible. In this example the bottom actually gives an easy separate
product argument by choosing the least fixed point of each slice.
Thus failure of (C) alone gives no counterexample.

A further consequence of Section 4 is useful without compactness.
Suppose a particular $F$ admits a jointly isotone $H$ with the two
properties of Section 2. If the comparability graph of $P$ has finite
diameter $d$, take only $R_j(x,y)=H_y^{d-j}(x)$ for $0\le j\le d$.
Start at level zero with any $a$ and a corresponding $y$. A path of
length at most $d$ suffices. Each step shortens the walk and increases
$j$ by one, so a fixed point is reached by level $d$. More generally,
if $F$ has no fixed point, for every integer $k\ge0$ and every pair
$a,y$ with $G(H_y^k(a),y)=y$, the distance from $a$ to the fixed points
of $f_y$ must exceed $k$. This is the precise obstruction to replacing
the infinite sequence in Section 3 with longer and longer finite ones.

## 6. A product theorem without compactness

**Corollary.** If one FPP factor has finite height and **either** FPP
factor has finite comparability diameter, the product has FPP. The two
bounds may hold on different factors. Neither width nor cardinality is
restricted.

Take $P$ of height $h$, so no chain has more than $h$ strict steps.
For every $F$, $H_y(x)=f_y^h(x)$ satisfies Section 2, since on comparable
starts the iterates can make at most $h$ strict steps in one direction.
If $P$ has finite diameter, Section 5 applies.

Suppose instead that $Q$ has diameter $d$. Choose $y_0\in Q$ and
$a\in\operatorname{Fix}(f_{y_0})$. For $t\le u$ and
$b\in\operatorname{Fix}(f_t)$ we have $b\le f_u(b)$, so Section 1
applied in $P$ gives a fixed point of $f_u$ above $b$. For $t\ge u$
one obtains a fixed point below $b$. Following a path from $y_0$ to
any $y$ in this way gives

$$
\operatorname{dist}_P(a,\operatorname{Fix}(f_y))
\le \operatorname{dist}_Q(y_0,y)\le d.
$$

By FPP of $Q$, choose $y$ fixed by $t\mapsto G(H_t^d(a),t)$.
The path from $a$ to a fixed point of $f_y$ now fits the budget $d$
in Section 5. This proves the corollary.

In fact a counterexample with $P$ of finite height would force more
than unbounded diameters. For *every* choice of $y_0,a$ as above,
every integer $k\ge0$ and **every** fixed point $y$ of the self-map
$t\mapsto G(f_t^{hk}(a),t)$, Section 5 and the same transport give

$$
k<\operatorname{dist}_P(a,\operatorname{Fix}(f_y))
\le \operatorname{dist}_Q(y_0,y).
$$

Write $g_k$ for these self-maps of $Q$. They all agree at $y_0$,
taking the common value $G(a,y_0)$. Their nonempty fixed point sets
would nevertheless escape every bounded ball about $y_0$.

**Gluing across a separating set.** In the case of finite-height $P$,
it suffices that $Q$ have a point $y_0$ with the following property.
After deleting $y_0$ and all points comparable to it from the comparability
graph, each remaining connected component lies at bounded distance from
$y_0$ in the original graph. The bound may depend on the component.
This permits both factors to have infinite diameter.

To prove this, continue under the counterexample hypothesis. Put

$$
S=\{t\in Q : f_t^h(a)=f_t^{h+1}(a)\}.
$$

For $t$ comparable to $y_0$, $f_t(a)$ is comparable to $a=f_{y_0}(a)$.
Hence $S$ contains the entire closed neighborhood of $y_0$. On $S$
all $g_k$ for $k\ge1$ agree, and their common value cannot equal $t$
since $(f_t^h(a),t)$ would then be fixed by $F$.

For each component $C$ of the graph outside $S$, choose a positive
integer $k_C$ bounding the distances of its vertices from $y_0$. This
is possible since deleting additional vertices can only split components,
and distances are measured in the original graph. Use $g_1$ on $S$ and
$g_{k_C}$ on $C$. Each comparable pair is either contained in $S$ or
contained in $S\cup C$ for some $C$. On each of these sets our map
agrees with a single isotone map. It has no fixed point on $S$, and
the escape inequality excludes fixed points on every $C$. This
contradicts FPP of $Q$.

More generally, for every $y_0$ and $a$ as above a counterexample would
require an unbounded connected component of $Q$ outside the indicated
set $S$. This last restriction uses the actual slice maps as well as
the factor orders.

**Moving the starting point.** The same conclusion holds if there
is a subset $E$ of $Q$ such that every component of its complement has
finite diameter in the ambient graph, and there are isotone self-maps
$u_0,\ldots,u_m$ of $Q$ with $u_0$ constant, $u_m(t)=t$ on $E$, and
$u_{i-1}(t)$ comparable with $u_i(t)$ for each $i,t$. The direction of
comparison may vary with $t$.

Indeed, let $u_0$ have value $y_0$ and put $A_0(t)=a$ with
$f_{y_0}(a)=a$. Set

$$
A_i(t)=H_{u_i(t)}(A_{i-1}(t)).
$$

Inductively these maps are isotone and $A_i(t)$ is fixed by
$f_{u_i(t)}$, since the input is fixed by the preceding, pointwise
comparable slice. Put $A=A_m$. Now use the isotone maps
$t\mapsto G(H_t^k(A(t)),t)$. They agree on $E$ and have no fixed point
there under the counterexample hypothesis. For any fixed point $t$
of one of these maps, Section 5 with starting point $A(t)$ gives

$$
k<\operatorname{dist}_P(A(t),\operatorname{Fix}(f_t))
\le 2\operatorname{dist}_Q(t,y_0)+\operatorname{dist}_P(A(y_0),a).
$$

The upper bound follows by going from $A(t)$ to $A(y_0)$, then to
$a$, then transporting $a$ to a fixed point of $f_t$. An isotone map
cannot increase comparability distance. Choose $k$ separately on each
component to bound the right side throughout it and glue as before.
All maps in the sequence are defined on $Q$. Only the last map needs
to agree with the identity, and only on the separating subset $E$.

## 7. A weaker hypothesis for posets without infinite chains

Suppose every chain of $P$ is finite, with no uniform height bound
required. In place of (C) it suffices to have a function
$L:P^{\mathbb N}\to P$ taking constant sequences to their constant value
and satisfying

$$
u_n\le v_n\ \text{for all sufficiently large }n
\quad\Longrightarrow\quad L(u)\le L(v).
$$

Indeed, $L$ ignores finite changes. Set $H_y(x)=L((f_y^n(x))_{n\ge0})$.
On comparable starts these iterates stabilize, so Section 2 holds.
Define $R_j(x,y)$ by applying $L$ to the sequence with term
$H_y^{\max(n-j,0)}(x)$ at index $n$. The sequences in the first equation
of (1) agree from $n=j+1$ onward. They yield exactly the required
compatible maps. The rest of the proof is unchanged. Condition (C)
itself implies existence of $L$ by imposing all the displayed constraints
and the constant values simultaneously, using evaluation at any
sufficiently late coordinate for each finite subsystem.

For a strict separation, vary the example in Section 5. Use an uncountable
index set $I$ and allow $b_S$ for every nonempty **countable** subset
$S\subset I$, including finite subsets. There is still no common upper
bound for all $a_i$, and iteration from the bottom still gives FPP.
For a sequence $u$ write $D(u)$ for the set of $i$ with $a_i\le u_n$
eventually. This is countable, being contained in the countable union
of the sets of indices below the individual terms. Send $u$ to the
bottom for empty $D(u)$, to $a_i$ if $D(u)=\{i\}$, and to $b_{D(u)}$
otherwise, with one exception. Whenever $u$ is eventually a constant
maximal point, use that point. This preserves constants. If $u_n\le v_n$
eventually then $D(u)\subseteq D(v)$. Whenever $L(u)$ is maximal, $u_n$
is eventually maximal, so the two sequences agree eventually. In the
other cases the inclusion gives $L(u)\le L(v)$ directly.

## 8. Finite check of the descent

Run `python3 check.py` from this directory. The script enumerates all
111,940 isotone product maps for the four ordered pairs of three-element
forks and their duals. It uses $H_y=f_y^3$, which is nonidempotent in
18,376 of these maps. It checks the finite version of (1) and the
path descent from 520,544 compatible starts, taking 182,160 upward
and 182,160 downward steps. These checks exercise the distinction
between a compatible sequence and a single idempotent. The infinite
compactness argument relies on the proof above.

## Literature and search limits

* [Roddy, *Fixed points and products* (1994)](https://doi.org/10.1007/BF01462225)
  and [Schröder, §8.1 (2012)](https://doi.org/10.1007/s40065-012-0049-7)
  give the finite-factor context.
* [Niederle, *Strengthened fixed point property and products in ordered sets* (2007)](https://doi.org/10.2478/s12175-007-0025-4)
  supplies the directional fixed point lemma and the predecessor of the
  path argument. The compatible sequence in (1) replaces the idempotence
  hypothesis in that argument.
* [Schröder, *Examples of powers of ordered sets with the fixed point property* (2006)](https://doi.org/10.1007/s11083-006-9040-2)
  gives examples of powers satisfying the FPP assumption.
* On 8 December 2026 the arXiv API was searched for “fixed point property”
  together with “posets” or “ordered sets”, and also with “product” in
  math.CO. Hexagon searches covered “fixed point property”, “isotone”,
  “posets” and “ordered sets”. No resolution of the general product
  problem was identified. Searches by wording cannot certify priority
  or rule out an independent solution.
