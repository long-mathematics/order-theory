# Reattaching a point in a two-level poset

**Problem 2 · Research note · 8 December 2026**

Can a finite poset on at least four points be recovered up to isomorphism from the multiset of its unlabelled one-point deletions? This note gives a sufficient criterion for two levels (no three-element chain, also called height one when counting edges) and minimum comparability degree at least two. The criterion handles arbitrary widths. It uses both sides of the deck to assign linear constraints to a single card. The general conjecture remains unresolved here.

## What the deck determines

Write the poset as a zero-one matrix with minimal points as rows and maximal points as columns. A one means the row is below the column. The two sides have intrinsic, different roles. Write a profile as a **multiset**, so adding or removing a degree changes its multiplicity by one.

The assumptions are recognizable from the deck. Every three-chain would survive in some card. Count comparable pairs across cards and divide by $n-2$ to obtain their total. Its difference from the count in a card gives the degree of the missing point. Minimum degree at least two guarantees that no card has an isolated point. The maximum row and column counts across cards give the two original side sizes, so each card identifies the side of its missing point.

Give every column $c$ a profile $B(c)$ consisting of the degrees of its incident rows. **All these profiles are recoverable.** The original row-degree histogram is known. In a column deletion each incident row drops one degree. If $h_i$ and $h'_i$ are the old and new counts and $u_i$ counts incident rows of old degree $i$, then

$$
h_i-h'_i=u_i-u_{i+1}.
$$

Solve downwards from the largest possible degree. This gives one profile for each column card.

For a row $x$ write $S(x)$ for the multiset of $B(c)$ over its incident columns. **The deck gives $S(x)$ for the point missing from each row card.** Indeed, deleting a row of degree $k$ changes a column profile only by possibly losing one occurrence of $k$. With $F$ and $F'$ the histograms of original and surviving column profiles, let $m(t)$ count neighbors of the deleted row with old profile $t$. Then

$$
F(t)-F'(t)=m(t)-m(t+\{k\}).
$$

Solve in decreasing order of profile size. Thus each row card comes with the complete missing signature $S(x)$, even when other cards are isomorphic to it.

## A reconstruction criterion

Fix a row card with missing degree $k$. In the card let $T(c)$ be the current profile of column $c$. Within a profile block $J_t=\{c:T(c)=t\}$, exactly $m(t+\{k\})$ columns need an added incidence. This already resolves a block if the number is zero or the whole block.

For extra equations, project every profile by erasing **all** occurrences of $k$. Project a row signature by applying this operation to each of its entries, retaining repetitions and empty entries. This projected signature for a surviving row is unchanged when $x$ is deleted. Group the card rows by this label. For each group $I$ we therefore know the multiset of original signatures of its members. Take the global signature multiset, remove one copy of $S(x)$, then restrict by projected label.

For each $I$, pool all entries of those original signatures into a histogram $F_I$. Pool the corresponding card entries into $F'_I$. The same downward recurrence gives

$$
F_I(s)-F'_I(s)=m_I(s)-m_I(s+\{k\}).
$$

Here $m_I(s)$ counts **incidences** from $I$ to neighbors of $x$ of original profile $s$. The recurrence holds because each such incidence survives, with the column profile losing one $k$.

Inside $J_t$, combine identical card columns into types $v$ of multiplicity $a_v$. Put $d_I(v)=\sum_{i\in I}v_i$. Solve for the number $z_v$ of columns of each type that need the missing row:

$$
\sum_v z_v=m(t+\{k\}),\qquad
\sum_v d_I(v)z_v=m_I(t+\{k\})\quad\text{for every }I,
\qquad 0\le z_v\le a_v,\quad z_v\in\mathbb Z.
$$

**Theorem.** If on some row card every block has a unique bounded integer solution, the poset is reconstructible. The same holds on interchanging the two sides. In particular, for each block requiring a genuine choice it suffices that the column vectors $(1,(d_I(v))_I)$ be linearly independent over the rationals.

**Proof.** Every reconstruction must have the chosen card and the histograms computed from the deck. Its attachment counts must therefore solve these equations. Once the counts are fixed, each choice of the selected copies within a type is equivalent under a permutation of identical card columns. These permutations act independently and preserve the card. Thus all possible reconstructions are isomorphic. Full column rank implies uniqueness because the true extension supplies existence. The column version follows by duality. ∎

The proof does not need a canonical correspondence between the surviving rows in different cards. It only uses pooled histograms within projection classes. Nonuniqueness of the integer system would merely make this test inconclusive. Extra constraints from the full deck could still distinguish the candidates.

## Exhaustive checks

Run from this directory with Python 3.10 or later, with assertions enabled.

```sh
python3 check.py 5 5
python3 check.py 6 5
python3 check.py 6 6
```

Each matrix is counted at the first successful stage, considering either side. Both dimensions refer to side sizes. All row and column sums are at least two.

| Stage | Sufficient information | 5 × 5 | 6 × 5 | 6 × 6 |
|---|---|---:|---:|---:|
| 0 | Uniform attachment within each card degree | 940 | 5,230 | 56,672 |
| 1 | Uniform attachment within each profile block | 100 | 752 | 15,265 |
| 2 | Every remaining block consists of identical columns | 2 | 0 | 41 |
| 3 | Full column rank after combining identical columns | 0 | 0 | 34 |
| 4 | Unique bounded integer solution despite rank deficiency | 0 | 0 | 0 |
| 5 | Inconclusive under the pooled test | 0 | 0 | 2 |
| | **Total** | **1,042** | **5,982** | **72,014** |

For example, the matrix below reaches stage 3. Neither a degree-only test nor the unrefined profile and identical-column tests certify it on either side.

```text
000011
000101
001011
010110
110000
111000
```

[The checker](check.py) enumerates sorted row masks, retaining the lexicographically least tuple over column permutations. A prefix of such a tuple must itself be least, since an improvement to the prefix also improves the sorted extended tuple. This proves the prefix pruning is exhaustive. The two sides are never identified under transposition. As an independent enumeration check, the 6 × 6 count is also obtained by the cycle-index calculation below.

The checker classifies known inputs by whether they meet the criterion. It takes the original profile histogram from the input and verifies the telescoping identities against the actual incident columns. It uses the genuine extension as the feasible witness when testing uniqueness. For the two remaining 6 × 6 cases, the checker separately enumerates all labeled reattachments to the first row card, compares full decks using canonical forms, and verifies that every successful reattachment is isomorphic to the input. The exceptions are the matrix with row masks (3, 12, 21, 26, 37, 50) and its bipartite complement, with canonical row masks (7, 11, 28, 45, 52, 58). The finite checks neither prove a general theorem about rank nor extend the known small-order computational frontier.

### Independent count

Run `python3 burnside.py` to reproduce the three totals. [Burnside's lemma checker](burnside.py) averages fixed matrix counts over all pairs of permutation cycle types, weighted by their multiplicities. A row cycle of length $r$ and column cycle of length $c$ split their rectangle into $g=\gcd(r,c)$ cell orbits. Choosing $j$ of them gives $\binom gj$ possibilities and contributes $jc/g$ to each row degree and $jr/g$ to each column degree in that rectangle. Process one row cycle at a time, rejecting row sums below two and capping accumulated column degrees at two. This check uses no canonical representatives.

## A limit of the linear test, and a way past it

The two exceptions above suggest looking more closely at what the pooled test loses. Run `python3 -B obstruction.py` for a [connected 22 × 22 example](obstruction.py) with degrees three and four. For each of the 44 cards, at least one block has multiple bounded integer solutions. The script constructs a symmetric incidence matrix, checks connectivity by two-step walks, and checks the ambiguity with exact integers. Symmetry transports the failure from one side to the other.

The design splits each side into four groups of sizes $4,6,8,4$. Call them $U_1,U_2,V,W$, respectively. The numbers of neighbors a point has in these groups are given below. The first column combines the two degree-three groups.

| Point | $U_1\cup U_2$ | $V$ | $W$ |
|---|---:|---:|---:|
| $U_1$ | 1 | 1 | 1 |
| $U_2$ | 1 | 2 | 0 |
| $V$ | 2 | 1 | 1 |
| $W$ | 1 | 2 | 1 |

The common profile of the $U$ columns gains one degree-three entry to become the $V$ profile, or one degree-four entry to become the $W$ profile. This creates ambiguities for deletions of either degree. The choice of edges within the groups makes some ambiguities survive even after pooling.

**The example itself is reconstructible.** The proof above recovers the entire multiset of row signatures $S$, which carries more information than the pooled equations. Delete row 0 in the supplied matrix and try all $\binom{22}{3}=1540$ labeled attachments. Exactly ten preserve the original multiset of column profiles $B$. Exactly one of those also preserves the multiset of signatures $S$. Every reconstruction can be represented by one of these attachments after choosing an isomorphism to this card. This gives a finite proof for the example and rules out an attempted proof of the general case by universal uniqueness of the pooled systems.

## Prior work and scope

* [Sands, *Order* 1, 311–313](https://doi.org/10.1007/BF00383609) develops the reconstruction question from the journal's original list.
* [Schröder, arXiv:2312.15135](https://arxiv.org/abs/2312.15135) treats ranks of nonextremal cards and minmax pseudo-similar pairs. The proof above avoids those results by identifying sides directly under a degree hypothesis.
* [Cintioli, arXiv:2610.12690v1](https://arxiv.org/abs/2610.12690v1), October 2026, claims the width-three case and explicitly distinguishes the height-one question. A [targeted arXiv search](https://export.arxiv.org/api/query?search_query=%28ti%3Areconstruction+OR+ti%3Areconstructible%29+AND+%28all%3Aposets+OR+all%3A%22ordered+sets%22%29&max_results=70&sortBy=submittedDate&sortOrder=descending) and the [Hexagon search](https://hexagonmath.org/api/v1/works?q=poset+reconstruction&limit=100) were checked on 8 December 2026. The latter returned no matches. Screening the broader Hexagon searches for “poset”, “ordered sets” and “reconstruction” found no relevant work. This limited search does not establish novelty.

The [second pass](twins.md) uses twin classes and quotient automorphisms for orders of arbitrary height.
