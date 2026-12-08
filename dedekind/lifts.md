# Higher prime powers for Dedekind numbers

**Problem 8 · Second pass · 8 December 2026 · Computational results for review**

The [first pass](README.md) found $D(10)\equiv736\pmod{2520}$.
Using larger subgroups of the symmetry group of the problem, including
duality, and an algorithm for counting multichains, we obtain the
following refinements.

| Number | Computed here | Combined result |
|---|---|---|
| $D(10)$ | $0\bmod 16$, $16\bmod 27$ | **$10816\bmod 15120$** |
| $D(11)$ | $1\bmod 8$, $6\bmod 9$ | **$537\bmod 2520$** |
| $D(12)$ | $0\bmod 4$, $0\bmod 9$ | **$72\bmod 180$** |
| $D(13)$ | $1\bmod 3$ | $4\bmod 6$ using the first pass |
| $D(15)$ | $1\bmod 3$ | Parity remains undetermined here |

For the first three rows we use the congruences $106\bmod 210$,
$117\bmod 210$ and $12\bmod 30$, respectively, of
[Pawelski, Szepietowski and Szepietowski](https://arxiv.org/abs/2611.13887v1).
The new restriction on $D(10)$ leaves one candidate per six allowed in
the first pass, or one per 72 allowed by the cited congruence. No estimate
of the magnitude or exact value of $D(10)$ follows from these residues.

## Signed actions

Use the [small-orbit formula](README.md) with all subgroups of index
strictly less than the desired prime power, and the same recursively
defined weights. For powers of two take a Sylow 2-subgroup of $S_n$
times the central involution sending an ideal $I$ to
$\{S:[n]\setminus S\notin I\}$. We encode the involution by swapping
two extra letters in a permutation. Their only function is to record a bit.

For a retained subgroup $H$, let $K$ be its kernel on the extra letters.
Work on the quotient $Q$ of the Boolean lattice by $K$. If $K=H$ use
ordinary ideal counting. Otherwise take any member of the other coset
with coordinate permutation $g$. It induces on $Q$ the order-reversing map

$$
[S]^*=[g([n]\setminus S)].
$$

Normality makes this well defined and independent of the chosen coset
representative. Its square is the identity because the square of the
group element belongs to $K$. An $H$-fixed ideal is precisely an ideal of
$Q$ containing exactly one of each pair $i,i^*$. A fixed site makes the
count zero.

To include $i$, include $\downarrow i$ and exclude $\uparrow i^*$.
An intersection forbids that branch and forces the opposite choice.
After doing all such forced choices, branch on any remaining pair and
delete the two forced regions from the remaining set. These regions are
exchanged by the involution. The included set is downward closed and the
excluded set upward closed, so the remaining induced order carries all
residual constraints. In particular no earlier exclusion can be below a
remaining point and no earlier inclusion above one. Memoize by the mask
of remaining sites. The empty mask has one completion. See
[signed.py](signed.py).

For $D(12)$ modulo four, the reduction is particularly short. Of the
64 subgroups at indices one and two, every term involving duality
either vanishes or has negligible weight modulo four. The pure
permutation subgroup gives 300,208,172 ideals on 126 orbits.

## Counting multichains

For powers of three use just a Sylow 3-subgroup of $S_n$. For many of
the larger ordinary terms, including some in the signed calculation,
the permutation group on the coordinates splits as $A\times B$ on
two disjoint sets. [The driver](lifts.py) verifies invariance and checks
that the product of the projection orders equals the group order.
The first projection is transitive of order $l$ on $l\in\{1,2,3\}$
letters. Its subset orbits are exactly the cardinalities. Consequently
$Q$ is a product of an $h=l+1$ element chain with the orbit poset $R$
of the second projection.

An ideal is a decreasing sequence of $h$ ideals of $R$, equivalently an
increasing one by reversal. On $J(R)$ start with the all-ones array and
apply the zeta transform $h-1$ times, then sum all entries. Each transform
replaces $f(Y)$ by $\sum_{X\subseteq Y} f(X)$ and so appends one endpoint
to the sequence.

For a transform, process the elements $j$ of $R$ in linear extension
order. For each ideal $Y$ containing $j$ add $f(Y\setminus\{j\})$ to
$f(Y)$ if the smaller set is an ideal. Every $X\subseteq Y$ contributes
exactly once, by adding $Y\setminus X$ in the unique prescribed order.
All intermediate sets are ideals. [The C++ code](chains.cpp) enumerates
ideals as sorted masks by deciding high bits first and forcing predecessors
on inclusion. For a fixed bit, deleting it from masks containing it
preserves their order, so a second pointer suffices for the lookup.
This takes $O(h|R||J(R)|)$ operations and linear storage in the number
of ideals, with checked unsigned 128-bit additions for these instances.

For example, the three 256-orbit terms in the tenth-number calculation
modulo 27 each have a base of 64 points with 2,068,224 ideals. Counting
four-term multichains gives 25,861,677,069,383,652,640 for each of them.
This exceeds the maximum unsigned 64-bit integer.

## Audit trail

Rows with identical ordered quotient and involution tables are combined.
Zero fixed counts and terms with coefficients divisible by the modulus
can be discarded. The sums below use the exact signed coefficients retained
by the program. Each trace gives quotient size, presence of duality,
coefficient and fixed count.

| $n$ | Modulus | Subgroups | Terms | Weighted sum |
|---:|---:|---:|---:|---:|
| 10 | 16 | 1,646 | [115](lift-10-16.txt) | 4,130,836,719,584 |
| 10 | 27 | 27 | [25](lift-10-27.txt) | 77,588,088,181,555,989,940 |
| 11 | 8 | 283 | [153](lift-11-8.txt) | 1,852,113,407,038,761 |
| 11 | 9 | 5 | [4](lift-11-9.txt) | 1,168,267,513,268,112,333 |
| 12 | 4 | 64 | [1](lift-12-4.txt) | 300,208,172 |
| 12 | 9 | 14 | [11](lift-12-9.txt) | 75,250,153,204,779,438 |
| 13 | 3 | 1 | [1](lift-13-3.txt) | 1,054,766,238,025 |
| 15 | 3 | 1 | [1](lift-15-3.txt) | 1,546,189,971,427,840,004,383 |

Use Python 3.10+ and GNU C++ with support for unsigned 128-bit integers.
Keep assertions enabled and allow several GiB of memory for $n=11$.

```sh
python3 -B certify.py
python3 -B lifts.py --audit
```

The first command verifies the unsigned subgroup lists. The second
verifies the signed subgroup lists using index-two kernels, checks the
weights, compiles the multichain counter in a temporary directory and
compares all eight traces. It also reproduces the known residues 12 and
14 modulo 16 at $n=8,9$. The audit option repeats the multichain counts
on the dual bases, counts base ideals separately, and repeats the
involution recursion with the opposite site order. These are internal
cross-checks. Independent replication is welcome. The optional GAP
generators are [groups.g](groups.g) and [signed.g](signed.g).
