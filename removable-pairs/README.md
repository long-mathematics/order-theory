# Removable pairs and the maximal elements incomparable to a minimal point

Research note · 8 December 2026 · Problem 7 · **Partial result**

For a finite poset $P$ on at least three points, a pair $p,q$ is removable if
$\dim P\le 1+\dim(P-\{p,q\})$, where dimension is the minimum number of linear extensions whose intersection is the order. The conjecture asks for one such pair.

**Update.** The [second pass](second-pass.md) rules out dimension at most four in arbitrary height and requires at least seven middle points of width at least four in any counterexample, using a [finite verification](boundary.py) at six.

**First result.** A counterexample of height at most three (height counts points) must have at least six middle points. Each minimal point must be incomparable with at least three middle points, and likewise for each maximal point. More generally, the argument below constrains the maximal points of the subposet incomparable with a minimal point in arbitrary height. I have not established priority for these deductions.

## Splitting an extension

Write $D(x),U(x)$ for strict downsets and upsets. Fix $p\parallel q$, put $Q=P-\{p,q\}$, and define

$$
A=D(p)\cap D(q),\qquad B=U(p)\cap U(q),\qquad
Z=\{z:z\parallel p,\ z\parallel q\}.
$$

For an extension $L$ of $Q$, the following are the possible losses, written in the order in which they occur in $L$.

* $z$ before $s$, for $z\in Z, s\in A$ incomparable.
* $t$ before $z$, for $z\in Z, t\in B$ incomparable.

**Lemma.** If some member of a minimum realizer of $Q$ avoids all these losses, the pair is removable. More generally, if the pair is nonremovable, *every* member of *every* minimum realizer of $Q$ has at least one loss witnessed by no other member.

**Proof.** Split a chosen $L$ into two orders. The first concatenates the following blocks, retaining $L$ inside each block.

$$
D(p),\quad p,\quad Q\setminus(D(p)\cup U(q)),\quad q,\quad U(q).
$$

The other interchanges $p,q$. These extend $P$ since the initial set is an ideal, the final set a filter, and $p,q$ are incomparable. They realize both directions of every incomparability incident to either point.

For the surviving points, record the two block indices using $-1,0,1$ for first, middle, last. An orientation $i$ before $j$ in $L$ disappears in both orders only when both indices of $i$ strictly exceed the corresponding indices of $j$. A positive index against a negative index in the opposite coordinate would imply $j<p<i$ or $j<q<i$, impossible. Thus the only possibilities are $(0,0)$ against $(-1,-1)$ or $(1,1)$ against $(0,0)$. These are exactly the listed losses. Extend each other member of the realizer arbitrarily to $P$. If all losses of $L$ occur in at least one other member, this is a realizer of size $\dim Q+1$. Such extensions exist by inserting deleted points successively after their predecessors. $\square$

In particular, the number of possible losses must be at least $\dim Q$ for a nonremovable pair. One can count only losses whose reverse is a critical ordered pair in $P$, since it suffices to reverse all critical pairs. The arguments below use the full list.

## A local test in arbitrary height

Fix a minimal point $a$ and let $I$ consist of all points incomparable with $a$. Unless $a$ is a least point, $I$ is nonempty. A least point can be removed for free, then any second point costs at most one by the one-point removal theorem.

1. If $I$ has a unique maximal point $u$, every member of $I$ is below or equal to $u$. The pair $a,u$ has no losses.
2. Suppose $I$ has exactly two maximal points $u,v$. If $w\in D(u)\setminus D(v)$, then $w\parallel v$. Any realizer after deleting $a,u$ has a member with $v$ before $w$. Every $z$ incomparable with both deleted points satisfies $z\le v$, while every common upper point is above $w$. Thus the indicated member avoids all losses. Interchanging $u,v$ gives the other case. Consequently a counterexample requires $D(u)=D(v)$.
3. With those downsets equal, suppose a maximal point $b$ is incomparable with $u$. If $b=v$, the minimal and maximal points $a,v$ are incomparable and have no losses. If $a\parallel b$ use $a,b$ directly. Otherwise delete $u,b$ and choose a member with $v$ before $a$. Every common lower point is below $v$. A point incomparable with $u,b$ either lies strictly above $a$ or is $v$ itself, since every member of $I$ except $u,v$ lies below $u$. No lower loss is possible and $b$ is maximal. Interchange $u,v$ for the dual choice of which of the two points to pair with $b$.
4. If $U(u)\subseteq U(v)$, then $a,u$ have no losses since every candidate $z$ lies below or equals $v$. Again interchange $u,v$ as needed.

Thus two maximal points of $I$ in a counterexample must have identical strict lower sets, incomparable strict upper sets, and both lie below every maximal point of $P$. If their common lower set is nonempty, pick $s<u$ and $t\in U(u)\setminus U(v)$. The point $t$ cannot be maximal, so $s<u<t<b$ for some maximal point $b$. If their common lower set is empty, then $I=\{u,v\}$ and $U(u)\subseteq U(a)$, which already gives a removable pair of minimal points by Trotter–Wang, Theorem 3.7. Thus any counterexample with exactly two maximal points of $I$ must have height at least four.

## Height at most three

Partition into minimal points $A_0$, maximal points $B_0$ and remaining middle points $M$. In a counterexample every minimal point is below every maximal point, by the lemma or the classical min–max removal theorem. No isolated point is possible. A unique minimal point or maximal point is removable for free. Two distinct minimal points cannot have nested strict upsets, by Trotter–Wang, Theorem 3.7 (and dually for maximal points).

Fix $a\in A_0$. For every other minimal point $c$, some middle point lies above $c$ but not above $a$, by nonnesting and completeness between the two extreme levels. Hence the maximal points of $I$ are precisely the middle points missed by $a$. There is at least one, and each of them has a nonempty lower set. The arbitrary-height test excludes one or two. Dually each maximal point misses at least three middle points.

For completeness here is the additional argument giving six. For a cover $a\prec m$ with $a$ minimal, one may split a member $L$ of a realizer of $Q=P-\{a,m\}$ into

$$
a,\ D(m)\setminus\{a\},\ m,\ Q\setminus D(m)
$$

and

$$
Q\setminus U(a),\ a,\ (U(a)\cap Q)\setminus U(m),\ m,\ U(m).
$$

Use $L$ within each block. The cover condition ensures both are extensions, and they give opposite orders on all incomparable pairs incident to $a$ or $m$. An orientation lost twice must have $s$ before $t$ in $L$, with $s\in U(a)\cap Q$, $t\in D(m)\cap Q$, and $s\parallel t$. This is the cover splitting used by Kelly–Trotter, Theorem 6.4.

Every minimal point must see at least two middle points. If it sees none, its upset is nested in every other minimal point's. If it sees only $m$, then $U(a)\cap Q=B_0$ and $D(m)\cap Q\subset A_0$, so no loss is possible. If it sees just $m,n$, a loss can only have $s=n$. Should any maximal point $b$ miss $n$, choose a member with $b$ before $n$. Since every possible $t$ is below $b$, this prevents all losses. Applying the same argument with $m,n$ interchanged proves that both must lie below every maximal point.

Now $|M|\ge 2+3=5$. At equality every minimal point sees exactly two middle points and both lie below every maximal point. Every middle point is above a minimal point, so all middle points lie below every maximal point, contradicting the dual missing-three bound. Thus $|M|\ge6$. $\square$

**The six-point boundary.** If $|M|=6$, then each extreme point must see *exactly three* middle points. Indeed, each middle point must have at least two minimal points below it and two maximal points above it. For if $D(m)=\{a\}$, the cover split of $a,m$ has no losses, and the other case is dual. Suppose a minimal point sees just $m,n$. Every maximal point sees both and at most one other middle point. Every $z\in M\setminus\{m,n\}$ must have two maximal points above it, but their strict downsets would both be $A_0\cup\{m,n,z\}$, violating nonnesting. The dual argument concludes the proof. Consequently each extreme level is described by a family of distinct triples on the same six points, with each point occurring at least twice on each side. Each family has size between 4 and 20.

## What remains

The first argument leaves six or more middle points. The [second pass](second-pass.md) handles six. The obstruction is simultaneous ordering. For three or more maximal points of $I$, a realizer can put different points before their respective witnesses in different extensions. The splitting lemma needs one member avoiding every private loss at once. The general conjecture remains unresolved here.

## Reproduction and sources

Run `python3 check.py` with Python 3.10 or later and assertions enabled. The script visits all strict orders compatible with the numerical order for sizes 3 through 7, including isomorphic repetitions (101,656 total). Through size 6 it checks both split orders and the exact loss formula for 293,982 choices of poset, incomparable pair and extension of the deletion. Through size 7 it checks the local witnesses as order implications. These are checks of the proof mechanics, not a computational determination of dimension.

* [Kelly and Trotter, Dimension Theory for Ordered Sets (1982), §6](https://trotter.math.gatech.edu/papers/31.pdf) gives the cover-rank method.
* [Trotter and Wang, Order 33 (2016), §3.2](https://doi.org/10.1007/s11083-015-9355-y) gives the classical reductions and the history of failed stronger conjectures.
* [Trotter's research problems](https://trotter.math.gatech.edu/rprob.html) gives the ordinary version. The [fractional result](https://arxiv.org/abs/1312.7332) and [local-dimension research](https://arxiv.org/abs/1803.08641) concern different parameters.
* On December 8, 2026, searches of [arXiv](https://arxiv.org/search/?query=%22removable+pair%22&searchtype=all) for “removable pair” and [Hexagon](https://hexagonmath.org/search?q=removable+pair) for “removable pair”, “poset dimension” and “poset” turned up no recent resolution of the ordinary conjecture. This is a limited search.
