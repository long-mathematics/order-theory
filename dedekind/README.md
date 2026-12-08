# Prime-power residues and parity of Dedekind numbers

**Problem 8 · 8 December 2026 · Computational results proposed for review**

**Update.** The [second pass](lifts.md) strengthens the tenth residue to $10816\bmod 15120$ and gives results for 11, 12, 13 and 15.

Let $D(n)$ count antichains of the Boolean lattice on $n$ coordinates,
including the empty family. Equivalently it counts upsets, or monotone
Boolean functions. The full exact value at $n=10$ is still out of reach here.

The calculations in this directory give

$$
D(10)\equiv 0\pmod 8,\qquad D(10)\equiv 7\pmod 9,
\qquad D(13)\equiv 0\pmod 2,\qquad D(17)\equiv 1\pmod 2.
$$

Combining the first two with $D(10)\equiv106\pmod{210}$ from
[Pawelski, Szepietowski and Szepietowski, arXiv:2611.13887v1](https://arxiv.org/abs/2611.13887v1)
gives **$D(10)\equiv736\pmod{2520}$**. This leaves one out of every
twelve previously eligible integers. We rely on their residues modulo
5 and 7. The computations below do not use their result for the residues
modulo 8 and 9. No priority claim is intended.

## 1. Keeping all small orbits

Let a finite $p$-group $G$ act on a finite set $X$. To count $X$ modulo
$p^k$ take all actual subgroups $H$ of index less than $p^k$, including
$G$ itself. **Include all conjugates.** Process in increasing order of
subgroup size, assigning

$$
c(H)=1-\sum_{J<H,\ [G:J]<p^k}c(J).
$$

Then

$$
|X|\equiv\sum_{[G:H]<p^k} c(H)|X^H|\pmod{p^k}.
$$

Indeed, a point with stabilizer $S$ contributes the sum of the weights
over retained subgroups of $S$. This is one for a retained $S$ and
zero otherwise. In the latter case its whole orbit has cardinality
divisible by $p^k$. This is a truncated subgroup-lattice inversion.
For $k=1$ it specializes to the usual fixed-point congruence.

Take a Sylow $p$-subgroup of the symmetric group on the coordinates.
The targets at $n=10$ are small enough to list the subgroup counts.

| Modulus | Group order | Index 1 | Index $p$ | Index $p^2$ | Quotient tables used |
|---|---:|---:|---:|---:|---:|
| 8 | 256 | 1 | 15 | 83 | 51 |
| 9 | 81 | 1 | 4 | omitted | 4 |

We combine identical ordered tables of principal ideals, summing their
weights. We omit terms with weight divisible by the modulus. No graph
isomorphism heuristic is needed.

## 2. Counting a fixed set

Take $X$ to be the upsets. An $H$-invariant upset is a union of orbits
on subsets. Put $A\le B$ on orbits when one representative of $A$
is contained in one of $B$. Representatives of the middle orbit in
two successive comparisons can be aligned by a group element, which
proves transitivity. Rank gives antisymmetry. Thus the fixed count is
the number of upsets of this quotient poset, equivalently its number
of antichains or ideals.

[The counter](count.py) uses a linear extension given by least binary
representative. Every proper subset of that representative has a
smaller mask. The principal ideal is obtained by uniting the ideals
of its one-element deletions and adjoining the orbit itself.
Two recursions are available.

1. For antichains take the first remaining orbit. Skip it, or select it
   and remove its entire upset. It is minimal in the remaining order.
2. For ideals take the last remaining orbit. This is maximal. Including
   it forces its whole downset in, while excluding it removes just the
   orbit itself. This works in the opposite order to the first recursion.

Both recursions memoize the remaining vertex set and use exact integers.
There is one choice for the empty poset. The largest retained quotient
has 162 points modulo 8 and 128 points modulo 9.

| Modulus | Weighted sum after aggregation | Residue | Trace |
|---|---:|---:|---|
| 8 | 4,129,727,396,264 | 0 | [51 terms](counts-8.txt) |
| 9 | 6,188,420,707 | 7 | [4 terms](counts-9.txt) |

For example, the second sum is
$-3(6526)+2(31798)+164689+6188212000$.
The sums count small orbits modulo the stated moduli. They are not
estimates for the magnitude of $D(10)$.

## 3. Self-duality gives a much smaller parity computation

For odd $n$, reserve the last coordinate. On the remaining $m=n-1$
coordinates partition into aligned blocks of distinct power-of-two
sizes from the binary expansion of $m$. Use all swaps of halves of
aligned dyadic subblocks. This is a 2-group, since each binary tree
group is built from two smaller ones and an interchange of the halves.
It commutes with the involution on monotone functions

$$
f^*(S)=1-f([n]\setminus S).
$$

Parity therefore equals the parity of the number fixed simultaneously
by the permutation group and duality. Write $U$ for the upset where
$f$ is one on the slice with last coordinate zero. Self-duality forces
the upper slice to be one exactly on those $S$ whose complement in
$[m]$ is outside $U$. The two slices are compatible precisely when
$U$ contains no complementary pair. For an upset this is equivalent
to containing no two disjoint sets, even allowing the two sets to
coincide. Indeed, any set disjoint from $A$ is contained in its
complement. The empty upset is allowed.

Consequently we count invariant intersecting upsets on $m$ coordinates.
Remove every orbit containing a disjoint pair. The remaining orbits can
be handled in two different ways.

* Count independent sets of a graph on eligible orbits. Join two orbits
  if some representatives are comparable or disjoint. An independent
  set is precisely a possible union of orbits of minimal members.
  The upset they generate stays intersecting because enlarging sets
  preserves nonempty intersection.
* Work with entire upsets. Excluding an orbit removes its downset.
  Including it forces all its supersets and rules out every orbit with
  a disjoint representative. The forbidden set is downward closed.
  No extra conflicts arise from the forced supersets because disjointness
  from a superset implies disjointness from the original set.

To test a pair of orbits one may fix the first representative and range
over the second orbit by transitivity of the action on the first.
[Both recursions](parity.py) return the following full fixed counts.

| $n$ | Subset orbits on $n-1$ coordinates | Eligible | Simultaneously fixed | $D(n)$ parity |
|---:|---:|---:|---:|---|
| 1 | 1 | 0 | 1 | odd |
| 3 | 3 | 1 | 2 | even |
| 5 | 6 | 2 | 3 | odd |
| 7 | 18 | 10 | 36 | even |
| 9 | 21 | 8 | 20 | even |
| 11 | 63 | 37 | 12,307 | odd |
| 13 | 126 | 74 | 13,159,694 | even |
| 17 | 231 | 113 | 21,059,362,435 | odd |

The gap is intentional. At $n=15$ there are 378 orbits and 274 eligible
ones because 14 splits into blocks of sizes 8, 4 and 2. The single
16-coordinate block at $n=17$ has much more symmetry. No inference
for 15 follows from the values on either side.

## 4. Reproduce

Use Python 3.10 or newer with assertions enabled in this directory.

```sh
python3 -B certify.py
python3 -B count.py
python3 -B parity.py
```

The first command verifies the supplied group files without GAP.
It closes the listed generators, checks the Sylow order by the valuation
of $n!$, and independently recovers all maximal subgroups at every
required level by enumerating homomorphisms onto the group of order $p$.
Every maximal subgroup of a finite $p$-group is an index-$p$ kernel,
and every retained subgroup can be reached by such a chain. The script
checks the sum of weights at each stabilizer and verifies every quotient
by direct subset containment. The second command compares both traces
and tests against [known values at 8 and 9](https://arxiv.org/abs/2304.03039).
The last command uses no group files.

For the slower alternative ideal count use `python3 -B count.py --audit`.
It can require several gigabytes of memory. To regenerate the group
data in a separate working copy run `gap -q -b groups.g`. Each line of
the resulting JSONL files gives the index, weight, and a list of
generators with zero-based permutation images. The supplied traces use
the included generator data. A different Sylow labeling can change the
aggregation, so regenerate traces with `python3 -B count.py --record`
only when intentionally changing the data.
