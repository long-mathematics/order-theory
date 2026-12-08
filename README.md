# Research notes on the original problems in *Order*

**Second pass · 8 December 2026 · AI-assisted drafts for independent review**

The editorial board of *Order* chose eight questions for the journal’s
[first issue](https://doi.org/10.1007/BF00396277). We use the order on
[page 103](https://page-one.springer.com/pdf/preview/10.1007/BF00396277).
The later [Dedekind installment](https://doi.org/10.1007/BF00367429)
lists the same eight and identifies the solution to question 5.
Question 3 is outside this project.

The most direct proposed theorem below is the dimension-four case of
question 7. The strongest numerical update is the sixfold refinement
of the modulus for the tenth Dedekind number. Each linked note gives
the hypotheses, proof or computation, and limits of the result.

| # | Question | Second pass |
|---|---|---|
| 1 | [Does the fixed point property pass to products?](products/) | A [sufficient condition](products/chain-separators.md) allows finite height on each comparability ball in one factor and a tree decomposition with bounded-diameter bags and chain intersections in the other. Any counterexample [restricts to one](products/normal-form.md) where every point moves to an incomparable point. The unrestricted case remains. |
| 2 | [Can one reconstruct a poset from its one-point deletions?](reconstruction/) | [Yes for a class with repeated points](reconstruction/twins.md) at arbitrary height and width. Collapsing points with identical strict lower and upper sets must remove at least three points, and all automorphism orbits in the quotient must have size at most two. The note gives further cases with two excess points. |
| 4 | [Which finite posets have the fixed point property?](fixed-points/) | A [39-state test](fixed-points/sections.md) classifies the minimal automorphic obstructions among width-three nice sections of horizon two at every height. Their proportion decays exponentially in the height. General recognition remains co-NP-complete. |
| 6 | [Which graphs are cover graphs?](cover-graphs/) | A [cycle criterion](cover-graphs/winding.md) reduces to a single winding test when the cycle space modulo squares has rank one. An infinite family in that class has an exact threshold. The criterion also extends to infinite graphs. General finite recognition remains NP-complete. |
| 7 | [Must some pair cost at most one dimension when removed?](removable-pairs/) | [Yes through dimension four](removable-pairs/second-pass.md). In any counterexample at least seven points must be neither minimal nor maximal, and four of these must be pairwise incomparable. The six-point boundary uses a finite verification. |
| 8 | [How many antichains does the Boolean lattice have?](dedekind/) | [Computed congruences](dedekind/lifts.md) combined with a [November 2026 preprint](https://arxiv.org/abs/2611.13887v1) give $D(10)\equiv10816\pmod{15120}$, $D(11)\equiv537\pmod{2520}$ and $D(12)\equiv72\pmod{180}$. Exact values remain out of reach here. |

[Kung answered question 5 affirmatively in 1985](https://doi.org/10.1007/BF00334848).
The [literature log](literature/) records arXiv and Hexagon searches.
We have not established priority or obtained independent peer review.
The [first pass](https://github.com/long-mathematics/order-theory/tree/3e278e6)
includes a separate product theorem for compact ordered spaces, a two-level
reconstruction calculation and a parameterized cover graph algorithm.

## Reproduce the computations

Use Python 3.10 or newer, NetworkX 3.7 and GNU C++ with 128-bit integer
support. The scripts use local data and require no network once dependencies
are installed. Keep assertions enabled and allow several GiB of memory.

```sh
python3 -m pip install -r requirements.txt
python3 -B verify.py
python3 -B dedekind/lifts.py --audit
```

The first driver runs up to four checks concurrently. It covers the first
Dedekind counts, unsigned subgroup data, reconstruction, the two fixed-point
tests, removable pairs and cover graphs. The separate command checks the
larger prime-power calculations, including the signed subgroups. It compiles
its C++ helper in a temporary directory. The GAP files are only needed to
regenerate the supplied subgroup lists.

Finite tests check specific arguments and calculations. For instance,
testing small product maps cannot certify the infinite compactness
argument. The notes give the mathematical reasoning separately.
