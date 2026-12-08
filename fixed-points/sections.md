# A 39-state test for minimal automorphic sections of horizon two

**Problem 4 · Second pass · 8 December 2026**

A finite poset is *minimal automorphic* if it has a fixed-point-free
automorphism and every proper retract has the fixed point property (FPP).
These are precisely the minimal obstructions under retraction. Indeed, a
fixed-point-free isotone map restricts to an automorphism on its eventual
image, and a suitable power retracts onto that image. Conversely a retract
without FPP gives a fixed-point-free map by composing the retraction with
such a map of the retract and then the inclusion.

We address the class $\mathfrak N_2$ of width-three nice sections of horizon
two. [Frank a Campo, §§4–5](https://arxiv.org/abs/2510.05640v4) gives the
word encoding and a recursive approach to 4-crown stack retracts, including
tables through height six. We test minimality directly, allowing *all*
proper retracts. Our test works at every height in this class. We have
not established priority. The general width-three question remains.

## How to use the test

The word $w$ of length $h\ge2$ starts and ends with 1. Its poset has rows
$0,\dots,h$, each a three-element antichain indexed modulo three. Every
point is below all points at least two rows higher. Between rows $i,i+1$,
column $j$ is below column $j$, and also below column $j+1$ exactly when
$w_i=1$. Thus a 1 denotes a 6-crown and a 0 a matching. These words index
the isomorphism types by Theorem 4.2 of the cited paper. We also allow
the single 1 for the ordinary 6-crown.

**Test.** Start at state 0 *after* the initial 1. For each remaining bit,
follow the corresponding column of [the table](states.txt). The last
column at the final state is 1 exactly for a minimal automorphic poset.
For example, 1011 visits $0,1,4,9$ and passes. The word 111 visits
$0,2,6$ and fails. All the posets lack FPP by simultaneous column rotation.
The question decided here is whether a smaller retract already lacks it.

## Derivation of the table

Minimality is equivalent here to the **absence of a noninjective
fixed-point-free isotone self-map**, by the eventual-image argument.
On a finite poset a point comparable to its image yields a monotone orbit
ending at a fixed point. Therefore each source point must map to an
incomparable point. Its image lies in its own row or one of the neighboring
rows. Two source rows at distance at least four have automatically ordered
images, and a collision can only arise at distance at most two.

The generating program [sections.py](sections.py) scans rows from bottom
to top. Before processing row $i$ each partial assignment is summarized by

* nine masks, one for each point of source rows $i,i+1,i+2$, specifying
  which of its nine potential targets satisfy all comparisons with
  previously processed points, and
* the occupied targets in rows $i-1,i,i+1$, or the permanent flag $-1$
  once a collision has occurred.

The bit position of a target relative to its own source row is three
times its row offset plus three plus its column. Initially all masks
allow every position and the occupied set is empty. At each step the
boundary letters $a,b,c$ are the bits from rows $i-1,i,i+1$ to their
successors, with sentinel 2 outside the word.

Intersect the current three masks with the incomparable targets that
actually exist. Try every triple of images from them. No within-row
comparisons are needed. Record repeated images within the triple and
against the occupied set, then shift the occupied set by one row.
Drop the current three masks and append three unrestricted ones.
For each of the next three source rows, intersect the mask of every
successor with the targets weakly above its newly assigned predecessor
image. The highest possible predecessor image is in row $i+1$, so $c$
is the last bit needed even for these future comparisons.

The masks impose all cross-row constraints by induction. Distant rows
need no information about older assignments, and a discarded target
can never be used again. Empty masks may be discarded as impossible.
Formal rows beyond the top cannot cause a false rejection here. The
immediate next row exists on each advance, and masks two or three rows
ahead always retain their formal top row since it is at least two levels
above every image so far. On the last row the program tests the remaining
triples directly for a collision.

Keep the **set** of all possible summaries along with the last two
boundary symbols. Reading another bit advances this deterministic state
by one row. At the end use a sentinel advance and then the last-row test.
Accept if the last bit is 1 and no collision is possible. Exhausting the
reachable states gives 485 states. Repeatedly subdividing by the acceptance
flag and the two successor classes until stable gives the 39 rows in the
table. This calculation terminates independently of the input height.

## Enumeration and rarity

Let $T_{ij}$ count how many of the two transitions from $i$ go to $j$,
and $b$ be the accepting column. Then the count at height $h$ is
$e_0^T T^{h-1}b$. Starting at height one the first twelve counts are

$$
1,1,0,3,2,7,12,19,43,60,134,211.
$$

The fraction of minimal types **tends to zero exponentially**. State 8 is
a rejecting sink. The table shows that every state has a path to it of
length at most five. Each independent block of five fair bits therefore
has conditional probability at least $1/32$ of reaching the sink if it
has not yet been reached. Among the $2^{h-2}$ words with both endpoints
fixed, a proportion at most $(31/32)^{\lfloor(h-2)/5\rfloor}$ can pass,
by considering only full blocks of interior bits.

Run `python3 -B sections.py` to regenerate and compare the table, check
the sink bound and counts, and compare with a direct point-by-point
search on every allowed word through height five. Use `--deep` to extend the direct search through height seven. The code also checks
reversal through height twelve and Farley's criterion for 6-crown stacks
through height 200. In fact the 1-transitions $0\to2\to6\to0$ prove
the latter pattern for all heights.

The same finite-memory argument applies for any fixed row size and fixed
horizon $k$ with complete comparisons at gaps at least $k$. Displacements
are at most $k-1$, and gaps of at least $3k-2$ impose no constraints.
With a finite alphabet encoding all comparisons at smaller gaps, one
can simply retain the images of the last $3k-3$ rows and a bounded
lookahead. This gives a finite automaton for existence of a fixed-point-free
map, and adding the collision flag tests for a noninjective one. The
39-state count is specific to the binary family above.
