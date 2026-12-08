# Two more reductions for the removable pair conjecture

8 December 2026 · Follow-up to the [splitting argument](README.md)

**Results.** No counterexample can have dimension at most four, irrespective of height. In any height, the middle subposet must have width at least four and at least **seven** elements. The six-middle-point exclusion below uses a finite exhaustive verification. I make no claim of priority.

Throughout, $A$ and $B$ are the minimal and maximal points of a putative counterexample $P$, and $M=P\setminus(A\cup B)$. From the standard reductions in the preceding note, every $a\in A$ lies strictly below every $b\in B$, both extreme levels have size at least two, and the strict upsets of distinct minimal points are incomparable under inclusion, as are the strict downsets of distinct maximal points. In particular $M$ is nonempty. Write $d=\dim P$. Every pair deletion leaves dimension at most $d-2$.

## Dimension at most four, in any height

Delete two members of $B$, leaving $Q$. If $d\le4$, then $Q$ has a realizer $L,L'$ of size two, since it still contains the antichain $A$. The minimal points of $Q$ are exactly $A$.

Let $x$ be the first nonminimal point in $L$. All its strict predecessors in $P$ belong to $A$. If it has only one, say $a$, the cover $a\prec x$ is removable by the cover split in the preceding note. Indeed there are no other strict predecessors to create losses.

Otherwise let $a,b$ be two predecessors with $a$ before $b$ in $L$. Then $b$ precedes $a$ in $L'$. In $Q$, every strict successor of $a$ occurs after $b$ in *both* orders. In $L'$ this follows by transitivity. In $L$ it follows because that successor is nonminimal and $b$ occurs before $x$. Consequently $U_Q(a)\subseteq U_Q(b)$. Both deleted maximal points were above both $a,b$, so this contradicts nonnesting in $P$. Hence $d\ge5$.

## Middle width in arbitrary height

In fact, $M$ must have width at least four and contain at least six points, without any height restriction.

Fix $a\in A$. Every other minimal point has a strict successor in $M$ incomparable with $a$, by nonnesting. Thus the maximal points of the subposet $I$ incomparable with $a$ all belong to $M$. The first note excludes a single maximal point of $I$. Suppose there are exactly two, $u,v$. Consider
$E_u=U(u)\setminus U(v)$ and $E_v=U(v)\setminus U(u)$. Both are nonempty and contained in $M$, by the local test of the first note.

If $E_u$ has a unique minimal member $t$, it lies below or equals every member of $E_u$ and is incomparable with $v$. In a realizer after deleting $a,u$, choose a member putting $v$ before $t$. All candidates $z$ for an upper loss satisfy $z\le v$. Every common upper point of $a,u$ is either above $v$ or belongs to $E_u$, hence follows $v$ in this order. The splitting lemma gives a removable pair. Consequently both $E_u$ and $E_v$ must have at least two minimal members. No member of either can be comparable with a member of the other, by transitivity. This gives four incomparable middle points in addition to $u,v$.

If $M$ had width at most three, partition it into at most three chains by Dilworth's theorem. Choose $a\in A$ below the bottom of one of those chains. Then $I$ misses that entire chain, so its maximal points occupy at most two chains, contradicting the preceding conclusions. This proves the width bound.

If $|M|\le5$, the exceptional case with exactly two maximal points of $I$ is impossible. Every minimal point therefore misses at least three middle points. If $M$ is an antichain the first note already rules this out. Otherwise choose $u<v$ in $M$ with $u$ minimal in $M$. At least two minimal points lie below $u$, since a single predecessor gives a removable cover. Each of these points sees both $u,v$ and at most two middle points in all. Their strict upsets are identical, a contradiction.

**Six middle points with a comparability.** Suppose $|M|=6$ and there are two maximal points $u,v$ of some $I$. The two exclusive sets above then exhaust the other four middle points. Since $D(u)=D(v)$, each minimal point below $u$ lies below all of $M$. There are at least two such minimal points, since $u$ is minimal in $M$ and a sole predecessor gives a removable cover. This contradicts nonnesting. The dual argument applies at the top. Every extreme point therefore sees at most three middle points.

If $u$ is minimal in $M$, at least two members of $A$ lie below it. It can have at most one strict successor in $M$, since two successors would force the same three middle neighbors for both members of $A$. Dually each maximal member of $M$ has at most one strict predecessor in $M$. Hence any comparison in $M$ is an isolated two-point chain $u<v$ there. It is also a cover in $P$. All remaining points above $u$ are maximal and all remaining points below $v$ are minimal. The cover rank is zero since $A<B$, so this pair is removable by the classical cover-rank criterion ([Kelly–Trotter, Theorem 6.4](https://trotter.math.gatech.edu/papers/31.pdf)). Thus the only remaining six-point case has $M$ an antichain, precisely the height-three case verified below.

## Necessary structure at dimension five

There is a more general constraint in arbitrary height. Take a realizer of $A\cup M$ with $t=d-2$ orders, repeating orders if needed. This is possible by deleting two members of $B$ and then restricting. In order $i$ let $x_i$ be the first member of $M$ and let $S_i=D(x_i)$. Each $S_i$ is contained in $A$ and has size at least two by the same cover argument.

* No point of $A$ is in every $S_i$. It would precede every member of $M$ in every order, so its strict upset would contain every other minimal point's strict upset.
* Each pair of distinct points $a,b\in A$ lies together in at most $t-2$ of the sets $S_i$, counting multiplicity. Nonnesting supplies $z,w\in M$ with $a<z$, $b\parallel z$ and $b<w$, $a\parallel w$. One order must put $a<z<b$ and another must put $b<w<a$. Neither can have $a,b$ both in $S_i$.

At $d=5$ the three points $x_i$ are therefore distinct, their strict lower sets intersect pairwise in at most one point, and the three sets have empty total intersection. If each minimal member of $M$ lies above at least $k$ points of $A$, inclusion–exclusion gives $|A|\ge 3k-3$. The dual conclusions hold at the other end.

There is also an interval restriction at $d=5$. Fix $i$. For every pair of members of $S_i$, the two orders other than $i$ put them in opposite orders by the witness argument just given. Thus these two orders restrict to mutually reverse lists on $S_i$. For every $z\in M$, $D(z)\cap S_i$ is an interval in one common list, possibly empty. Indeed, order $i$ puts all of $S_i$ before $z$, and the other two orders select an initial segment and a final segment of the same list. This argument requires no bound on height.

## A general upper bound at height three

Suppose now height is at most three. The middle points form an antichain. Associate to each extreme point its **row**, the subset of $M$ comparable to it. The preceding note shows that every row misses at least three middle points, and $m=|M|\ge6$.

We show $d\le m-1$. A permutation of the middle points with a cut into a left and a right block defines one extension. Insert each minimal point just before its first neighbor in the left block, or at the end of that block if it has none. Dually, insert each maximal point just after its last neighbor in the right block, or at the start of that block if it has none. Break ties arbitrarily. Concatenate the resulting blocks. Every prescribed comparability holds, including all comparisons from $A$ to $B$.

Choose distinct $u,v\in M$ and a derangement $\pi$ of $W=M\setminus\{u,v\}$. Take one permutation beginning with $v$ and ending with $u$. For each $w\in W$, take a permutation beginning with $w,u$ and ending with $v,\pi(w)$. Fill unused positions arbitrarily. Cut all these permutations after the second position, so the last two positions belong to the right block.

Every point except $u$ occurs first, so each such point precedes every minimal point that misses it in some extension. If a minimal point misses $u$, it misses some $w\in W$ too, so the permutation starting with $w,u$ works. Dually every maximal point precedes each middle point it misses in some extension. The opposite orders hold as well, since each middle point occurs on each side of the cut. Middle pairs occur both ways because every point other than $u$ occurs first and $u$ can precede any specified other point by a suitable choice of $w$. For two different minimal points $a,c$, choose a middle neighbor of $a$ missed by $c$. Some extension puts that neighbor before $c$ and so puts $a$ before $c$. Interchanging $a,c$ gives the reverse, and the dual argument handles maximal points. This proves the bound.

## The six-middle-point case

If $m=6$, the two bounds force $d=5$. Each extreme level is a family of distinct triples on the same six points, with each point occurring at least twice per side, by the preceding note. Call the families $\mathcal A$ and $\mathcal B$.

Deleting two maximal points leaves dimension at most three. Restrict three realizing orders (repeating if necessary) to $M$. For every $T\in\mathcal A$ and every $x\notin T$, some order puts $x$ before the minimal point corresponding to $T$, hence before all of $T$. Only the first three positions can do this, since the three elements of $T$ must follow $x$. We call this **covering** $T$ by the three ordered prefixes. Reversing the orders after a deletion of two minimal points yields the same necessary condition for $\mathcal B$.

The following finite statement contradicts $d=5$.

**Finite lemma.** Suppose two families of triples on six points each admit such a cover by three ordered prefixes, and each point occurs at least twice on each side. Then the three-level poset they specify, with all minimal points below all maximal points, has dimension at most four.

**Exhaustion and verification.** Run `python3 boundary.py` in this directory. The code uses only the standard library. Here are the complete reductions used in the computation.

1. For one side, relabel the first ordered prefix to $(0,1,2)$. Enumerate the unordered pair of remaining ordered prefixes, allowing repetition. There are $\binom{121}{2}=7260$ choices. For each, form the family of *all* covered triples. Discard a family only if a point occurs fewer than twice, since no subfamily can repair that.
2. Expand under all permutations of the six labels, skipping families already contained in a retained one. Processing by decreasing size, and always adding an entire orbit, makes this containment test valid for all relabelings of the skipped family. Every original side is contained in some retained family. There are 3,540 retained families in eight orbits.
3. A simultaneous relabeling may normalize the lower family to one of eight representatives. The upper family must still run over **all** 3,540 possibilities, since its relative labeling matters. The resulting 28,320 instances suffice. Passing from a verified pair of supersets to the desired subfamilies just deletes some extreme points and restricts the four realizing orders.
4. For each instance the program finds four permutations with a cut after position three. Five patterns for their unordered left blocks suffice after relabeling. For each pattern the program tries internal orders on the left and right separately, reading the right in reverse for upper coverage. These patterns are merely a way to find witnesses. Even if the search missed some possible orders it would still have to supply a full certificate for **every** instance.
5. The verifier constructs the four orders by the insertion rule above. It checks each is a permutation of the entire ground set. It intersects their strict predecessor sets for every point and compares the result with the poset defined directly from the two families. No inference from the success of a search heuristic is needed.

The cumulative numbers verified after each pattern were 27,834, 27,878, 28,181, 28,280 and 28,320. This proves the finite lemma and excludes the boundary. The argument does not yet handle arbitrary height-three posets with seven or more middle points.

## Sources and scope

The [original note](README.md) gives sources for the classical pair-removal results. [Douglas West's problem page](https://dwest.web.illinois.edu/openp/rempair.html) also attributes the numerical incomparable-pair rank criterion to Kelly and Trotter. The first note uses a particular extension avoiding the losses, which can work even with many possible losses.

A second direct [arXiv search](https://arxiv.org/search/?query=%22removable+pair+conjecture%22&searchtype=all) on 8 December 2026 returned the fractional and local dimension papers. Searches of [Hexagon](https://hexagonmath.org/search?q=removable+pair) for “removable pair”, “dimension of posets” and “posets” did not locate a solution of the ordinary version. These checks are limited to the queried metadata and wording.
