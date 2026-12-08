# Research notes on the original problems in *Order*

**8 December 2026 · AI-assisted drafts for independent review**

The editorial board of *Order* chose eight questions for the journal’s
[first issue](https://doi.org/10.1007/BF00396277). Here are six investigations,
numbered by their position on [page 103](https://page-one.springer.com/pdf/preview/10.1007/BF00396277).
The strongest claims to check first are the product theorem and the Dedekind
congruences. The unrestricted product, reconstruction and removable-pair
conjectures remain unresolved here.

| # | Question | Result and limit |
|---|---|---|
| 1 | [Does the fixed point property pass to products?](products/) | A proposed proof when one factor satisfies a compactness condition on order inequalities answers [Schröder’s Question 8.10](https://doi.org/10.1007/s40065-012-0049-7) in the negative. Two countable powers of finite posets, each already having the property, cannot lose it in their product. There are also separate finite-height results. |
| 2 | [Can one reconstruct a poset from its one-point deletions?](reconstruction/) | A criterion using the degrees of neighbors handles 72,012 of the 72,014 two-level cases with six points per side and minimum degree at least two. Full deck comparison resolves the other two. A 44-point example shows the limit of the linear criterion. |
| 4 | [Which finite posets have the fixed point property?](fixed-points/) | A formula determines all possible invariant blocks of fixed-point-free maps on a lexicographic sum. It gives an algorithm for bounded arity based on earlier structural work. General recognition remains co-NP-complete. |
| 6 | [Which undirected graphs are cover graphs?](cover-graphs/) | A cycle-based recognition algorithm leaves one integer variable per independent cycle dimension remaining after imposing four-cycle equations. This yields polynomial time when this dimension is fixed. General recognition is NP-complete. |
| 7 | [Must some pair cost at most one dimension when removed?](removable-pairs/) | Any counterexample with no four-element chain must have at least six points that are neither minimal nor maximal. The note describes the structure required at equality. |
| 8 | [How many antichains does the Boolean lattice have?](dedekind/) | We obtain $D(10)\equiv736\pmod{2520}$ using a November 2026 preprint for two prime residues. Separate symmetry counts give even $D(13)$ and odd $D(17)$. The exact tenth number remains unknown here. |

Question 3 is outside this project. [Kung answered question 5 affirmatively in 1985](https://doi.org/10.1007/BF00334848).
The [literature log](literature/) records the arXiv and Hexagon searches.
The individual notes distinguish prior results, proposed proofs and finite
tests. We have not established priority or obtained independent peer review.

## Reproduce the computations

Use a Python environment with NetworkX 3.7 for the graph atlas check.
The other checks use the standard library. No network access is required
once the dependency is installed.

```sh
python3 -m pip install -r requirements.txt
python3 -B verify.py
```

The driver runs up to four checks concurrently. It includes the two
Dedekind counting recursions, the independent subgroup check, the
two-level enumeration and its Burnside count, and the graph atlas.
For a smaller run use the commands in a single note. Keep Python
assertions enabled. The optional GAP program regenerates the included
subgroup data.

The finite tests check specific arguments and calculations. In particular,
testing product maps of small posets cannot certify the infinite compactness
argument. The notes give the mathematical reasoning separately.
