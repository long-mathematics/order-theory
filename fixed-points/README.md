# Which blocks can remain invariant under a fixed-point-free map?

**Problem 4 · 8 December 2026 · Finite structural reduction**

A finite poset has the fixed point property (FPP) when every isotone self-map
fixes a point. Recognition is [co-NP-complete](https://doi.org/10.1007/BF00338740).
There are useful exact criteria, including the [forbidden retract criterion](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/2FBEB37370F56A824AC78ACDC028FD8D/S0008439500064353a.pdf/retracts-and-the-fixed-point-problem-for-finite-partially-ordered-sets.pdf).
The following approach computes a whole family of possible invariant-block
patterns in one pass. It builds on the choice map and lexicographic sum
characterization of [Höft and Höft, 1991](https://doi.org/10.1515/dema-1991-1-227).
The decision principle has substantial prior art. We make no priority claim.

## The support formula

Let $P=\sum_{i\in T}P_i$ be a finite lexicographic sum of nonempty blocks.
Elements of different blocks compare exactly as their indices do in $T$.
Put $B=\{i:P_i\text{ lacks FPP}\}$. For a self-map $f$, write
$S(f)=\{i:f(P_i)\subseteq P_i\}$. Consider the following family, computed
entirely on the index poset.

$$
\mathcal A(T)=\{\operatorname{Fix}(h): h:T\to T\text{ isotone},
\quad h(i)=i\text{ or }h(i)\parallel i\text{ for every }i\}.
$$

**Theorem.** The possible supports $S(f)$ of fixed-point-free isotone maps
on $P$ are exactly the sets $S\in\mathcal A(T)$ with $S\subseteq B$.

**Forward direction.** In a finite poset a fixed-point-free isotone map
must take every point to an incomparable point. Indeed, starting with
a comparable pair $x,f(x)$ would give a monotone orbit and hence a fixed
point. For each block with some image outside itself choose such an
image and let $h(i)$ be its block. Otherwise put $h(i)=i$.
Any choices preserve order because every point of a lower block precedes
every point of a higher one. An external image lies in an incomparable
block by the orbit argument. The fixed indices give exactly $S(f)$,
and each restricted map there witnesses failure of FPP.

**Reverse direction.** For $i\in S$ use any fixed-point-free isotone map
inside its block. For $i\notin S$ send the whole block to a chosen
representative of $P_{h(i)}$, using one common representative per target.
If $i<j$ and $h(i)<h(j)$ the images are ordered. If $h(i)=h(j)$ neither
index can be fixed, since the other would move to a comparable index.
The images then agree. These are all comparisons. The map is fixed-point-free
and has exactly the required support.

## Consequences and algorithm

* The inclusion-minimal members of $\mathcal A(T)$ are exactly the
  minimal sets of blocks that must be allowed to fail FPP to make the
  whole sum fail. Equivalently, the good blocks must hit every member
  for the sum to have FPP. The empty support makes that impossible.
* For decisions, replace every good block by a singleton and every bad
  block by a two-point antichain. The theorem preserves even the family
  of possible supports. The construction lifts an actual witness back.
* In a chain of indices, every index is fixed, so one good block suffices.
  On two incomparable indices a swap gives empty support.
  On the three-point fork with bottom $b$ and tips $x,y$, the minimal
  support is $\{b\}$, realized by exchanging the tips. Only the bottom
  block determines FPP.

For a supplied nested sum expression compute the bad bits bottom-up.
At a node with $k$ children try at most $\prod_i(1+|\operatorname{Inc}(i)|)$
maps, where $\operatorname{Inc}(i)$ is the set of indices incomparable
to $i$. Check order only on covers, recording the fixed-index mask.
If only the decision is needed, forbid the self option on good children.
For an expression of arity at most $w$, no unary nodes, and $n$ singleton
leaves, this gives $O(n w^{w+2})$ time after the quotient orders are
available. Tables for repeated skeletons can be reused. This parameter
can be arbitrarily large on indecomposable inputs.

There is also a polynomial shortcut on an individual skeleton. Delete
unsupported choices across each cover in both directions until stable.
An empty domain means FPP. If all domains now have at most two values,
encode each as a Boolean variable with a unit clause for a singleton.
For each forbidden ordered pair of choices on a cover add the clause
excluding their conjunction. This is exactly 2-SAT. More generally,
branch on every remaining domain of size greater than two and apply
the same test. This algorithm decides the original finite problem even
with singleton blocks, though its worst case remains exponential.

## Independent check

Run `python3 check.py`. For each naturally labelled skeleton through five
points, substitute singletons and two-point antichains with total size at
most six. Independently enumerate fixed-point-free maps of the expanded
poset by backtracking and compare their **entire support family** with
the formula. All 2,648 inflations on 407 skeletons agree. Isomorphic
repetitions are included. The program checks the support theorem, not
the optional 2-SAT shortcut.

The [second pass](sections.md) gives a finite-state classification of minimal automorphic sections of width three and horizon two.
