# A restriction of any putative product counterexample

**Research note · 8 December 2026**

The following reduction of [Rival's product problem](https://doi.org/10.1007/BF00396277)
requires no bound on heights, widths or diameters. It uses choice.
It does not prove that the restricted counterexample is impossible.

**Proposition.** Suppose posets $P,Q$ have the fixed point property
(FPP) and $F:P\times Q\to P\times Q$ is isotone and fixed-point-free.
There exist nonempty convex subposets $P'\subseteq P$ and
$Q'\subseteq Q$, each still having FPP, such that $P'\times Q'$ is
$F$-invariant and

$$
z\text{ is incomparable with }F(z)\qquad (z\in P'\times Q').
$$

Thus finding even one point comparable to its image for every isotone
map on every product of two FPP posets would settle the entire problem.
The quantification over the factors matters, since we pass to subposets.

## Why the restricted factors inherit FPP

Let $X$ have FPP and let $L,U$ be chains in $X$ with $l\le u$ whenever
$l\in L$, $u\in U$. Either chain may be empty. Write

$$
I=\{x\in X : (\forall l\in L)\ l\le x,\quad
(\forall u\in U)\ x\le u\}.
$$

Choose an increasing ordinal-indexed cofinal sequence in $L$ and a
decreasing ordinal-indexed coinitial sequence in $U$, as in
[the cut argument](chain-separators.md). Given any isotone self-map of
$I$, extend it to $X$ as follows.

1. At a point failing a lower inequality, return the first term of the
   lower sequence that is not below the point.
2. At any remaining point failing an upper inequality, return the
   first term of the upper sequence that is not above the point.
3. Use the given map on $I$.

Along an increasing pair, the applicable regions can only move from
the lower region through $I$ to the upper region, possibly skipping
$I$. Every value on a lower region is below every value on $I$, and
every value on $I$ is below every value on the upper region. Lower
values are also below upper values. Within either outside region the
first-failure rule is isotone. Thus the extension is isotone and has no
fixed point outside $I$. Applying FPP also to the hypothetical extension
from the empty interval proves that $I$ is nonempty, and applying it to
arbitrary extensions proves FPP of $I$.

This is the same first-failure device as in
[Niederle (2007), Lemma 3](https://doi.org/10.2478/s12175-007-0025-4).
It does not require suprema in $X$ or closure of FPP under arbitrary
convex restrictions.

## A maximal pair of chains

Choose, by Zorn's lemma, a coordinatewise inclusion-maximal pair
$(L,U)$ of chains in $P\times Q$ with

$$
l\le F(l)\quad(l\in L),\qquad F(u)\le u\quad(u\in U),\qquad
l\le u\quad(l\in L,\ u\in U).
$$

The empty pair is allowed and the union of an increasing family of
pairs is admissible. The common interval between the chains factors as
$P'\times Q'$ by projecting both chains to each coordinate. The
preceding argument applies to both projected pairs. If $z$ belongs
to this product then $l\le F(l)\le F(z)\le F(u)\le u$ for all
available bounds, with the two sides read independently if one chain
is empty. Thus the product is invariant.

If $z\le F(z)$ in this product, then both $z$ and $F(z)$ can be
adjoined to $L$. They are comparable to all its elements, remain below
$U$, and isotonicity gives $F(z)\le F^2(z)$. Maximality puts both in
$L$. But $z$ bounds $L$ from above, so $F(z)\le z$, a contradiction.
The dual argument excludes $F(z)\le z$.

## An additional local test

In this restricted product write $F(x,t)=(f_t(x),G(x,t))$. For every
$t$, if $b$ is fixed by $f_t$, then $G(b,t)$ is incomparable to $t$.
In fact if $a$ is comparable to such a $b$, then $G(a,t)\ne t$,
since the two outputs in $Q'$ would otherwise make $G(b,t)$ comparable
to $t$. The symmetric assertion holds with the factors exchanged.

A stronger test uses an isotone function $A:Q'\to P'$. By FPP of
$Q'$ there is a $t$ with $G(A(t),t)=t$. For every such $t$,
$A(t)$ is incomparable to *every* fixed point of $f_t$. Consequently
there can be no isotone choice of points merely within comparability
distance one of the slice fixed point sets, even though the closest
fixed point need not be selected consistently across slices.

This last obstruction is weaker than a full solution. Exact isotone
selection is already known to impose a stronger condition than FPP
in related settings, as discussed in
[Schröder's survey, §8](https://doi.org/10.1007/s40065-012-0049-7).
