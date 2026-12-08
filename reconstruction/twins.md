# Reconstructing posets with repeated points

**Problem 2 · Second approach · 8 December 2026**

Two points are twins if they have identical strict lower sets and identical strict upper sets. Collapse each twin class to one point to obtain the twin-free quotient $Q$. Write $q=|Q|$, put $w_i$ equal to the size of class $i$, and write $e=|P|-q$ for the number of excess points. Replacing each $i$ by an antichain of size $w_i$ recovers $P$. Two assignments give isomorphic orders exactly when they agree up to $G=\operatorname{Aut}(Q)$.

Here are two sufficient conditions, independent of the height and width of $P$. The deck is the multiset of unlabelled one-point deletions. Throughout, $|P|\ge4$.

* **Multiplicity condition.** Suppose $e\ge2$. In any counterexample, on **each** $G$-orbit separately, the number of classes of size $j$ must be at least the number of classes of size $j+1$, for every $j\ge1$. In particular $P$ is reconstructible if any class has size larger than the size of its quotient orbit.
* **Small orbits.** Suppose all $G$-orbits have size at most two. Then $P$ is reconstructible if $e\ge3$. For $e=2$, it suffices that the graph linking the two-point orbits by comparability matchings is a forest. A more general signed-walk test is given below.

These results do not require recognizing a particular twin in advance. They address a class of blow-ups of arbitrary orders. They leave twin-free posets, among others, outside their scope.

## 1. Recovering the quotient and the weight data

If $e>0$, the largest quotient size among cards is exactly $q$. Deleting from a nonsingleton class preserves every quotient point, so distinct classes remain distinguishable. Deleting a singleton removes a quotient point and may also merge others.

A twin-free order on $n$ points has some twin-free card. To see this, encode each point by the vector recording its relation to each point, using $-1,0,1$ for below, incomparable or equal, and above. Equal vectors are precisely twins. If deleting coordinate $i$ produces twins among survivors, some two distinct original vectors differ by a nonzero multiple of the $i$th unit vector. This cannot occur for all $n$ coordinates because the differences of $n$ vectors span a space of dimension at most $n-1$. Thus a maximum card quotient of size at most $n-2$ certifies $e\ge2$ and identifies $Q$. No competing reconstruction can be twin-free or have just one excess point.

Keep the cards of quotient size $q$. These give the orbits of $w-\mathbf e_i$ for $w_i\ge2$, each appearing $w_i$ times, where $\mathbf e_i$ is the coordinate unit vector. Call these the retained cards. If there are $L$ of them, the number $a_1$ of singleton classes is $n-L$. Let $a_j$ be the number of classes of size $j$ and $T_j$ the total number of classes of size $j$ across retained cards. Then

$$
T_j=(L-j\,\mathbf1_{j\ge2})a_j+(j+1)a_{j+1}.
$$

This recurrence recovers the whole histogram. Comparing each retained card's histogram to the original identifies the decremented size $j$. Give each such card weight $(j-1)/j$. The result is precisely the ordinary one-deletion deck of the multiset with multiplicities $w_i-1$ under $G$. It has total mass $e$.

For a $G$-orbit $O$, let $b_t$ count its sites with excess $t=w_i-1$. The weighted total of sites of excess $t$ in $O$ across this new deck is

$$
(e-t)b_t+(t+1)b_{t+1}.
$$

When $e\ge2$, the original total excess in $O$ is the sum of the surviving excesses in $O$ across the new deck divided by $e-1$. The global count at excess $e$ is either zero or one, and if it is one its orbit is identified by the recovered orbit totals. This determines $b_e$ for every orbit. Solving the displayed recurrence downward for $t=e-1,\ldots,0$ gives all the orbit histograms.

## 2. A local incidence obstruction

Suppose $w,w'$ are inequivalent reconstructions. Average each coordinate assignment uniformly over its $G$-orbit and subtract the two probability vectors to form $f\ne0$ on labelled assignments. The two orbits have the same histogram in each $O$. For a fixed $O$ and $j\ge2$, the operation of summing over all changes of one $j$ to $j-1$ in $O$ annihilates $f$. Indeed the orbit histogram identifies this kind of card, every such deletion has the same multiplicity $j$, and distributing the result uniformly over its orbit is equivalent to averaging before deletion.

Freeze all other sites, including every site of $O$ outside the two indicated colors. In this slice a coloring is a $k$-subset of the $m$ remaining sites, with $k=a_j(O)$ and $m-k=a_{j-1}(O)$. Here $a_j(O)$ counts sites of weight $j$ in $O$. The operation above is the down operator $D$ sending a subset to the sum of the subsets obtained by removing one member. Slices do not mix because the outside values and the union of both colors are unchanged.

Let $U$ be the up operator, adjoint to $D$ in the orthonormal subset basis. On level $k$, the identity $DU-UD=(m-2k)I$ follows by canceling the off-diagonal exchanges. Hence

$$
\lVert Dv\rVert^2=\lVert Uv\rVert^2+(2k-m)\lVert v\rVert^2.
$$

For $k>m/2$ this is injective, contradicting a nonzero slice of $f$. This proves the multiplicity condition.

**Consequences.** On an orbit of size $s$, the sum of all weights is at most $s(s+1)/2$ in any counterexample. In fact, arranging the weights increasingly, the $i$th cannot exceed $i$, since every smaller positive value must occur. Thus $n>\sum_O |O|(|O|+1)/2$ suffices when $e\ge2$. The orbitwise statement is stronger than this global bound.

## 3. Two-point orbits and the remaining bit of information

Under the small-orbit hypothesis, Section 2 leaves only singleton orbits with weight one and pairs of weights $(1,1)$ or $(1,2)$. Call the latter pairs active. There are exactly $e$ of them.

Each orbit is an antichain, since a finite-order automorphism cannot move a point strictly upward or downward. Relations between two two-point orbits have uniform direction when present, as strict comparison increases the height of a point. Transitivity of the group on each pair makes the incidence matrix empty, complete or a perfect matching. A singleton orbit has uniform relations to each pair.

Make a graph $H$ on the pair orbits with an edge for each matching. Choose a naming $0,1$ in every pair. Label a matching $+1$ when it preserves the names and $-1$ when it swaps them. An automorphism flips both ends of any matching together. Conversely, flipping all pairs in any one component of $H$ preserves every relation. Thus the group action consists exactly of independent component flips.

The assignment up to isomorphism is determined by the relative bits of every two active pairs in the same component, where a bit records which point was doubled. When $e\ge3$, choose a third active pair. Its decrement card identifies the omitted pair by the orbit histograms and gives the desired relative bit for the first two. These relative bits determine all component assignments up to simultaneous flips. This proves the first part of the small-orbit assertion.

### Detecting two active pairs by walks

When $e=2$, pairs in different components can be flipped independently. Suppose the active pairs $u,v$ lie in the same component. Let $S$ be the signed adjacency matrix of $H$, with zero diagonal. If

$$
(S^d)_{uv}\ne0\quad\text{for some }d\ge1,
$$

then $P$ is reconstructible. By Cayley–Hamilton the first such $d$ is at most $|H|-1$ where $|H|$ counts pair orbits. This holds in particular when there is a unique shortest path, or when the edge signs can be made positive by renaming points inside pairs.

To prove the test, let $A$ be the ordinary adjacency matrix of the comparability graph of $Q$, and let $a,b$ be the two doubled sites in $u,v$. For the difference of coordinate vectors $h_i=\mathbf e_{i,0}-\mathbf e_{i,1}$ one has $Ah_i=\sum_j S_{ji} h_j$. Vectors constant within pairs form the orthogonal invariant complement of the span of the $h_i$. Consequently the difference between the two possible values of $(A^r)_{ab}$ on flipping $b$ is $\pm(S^r)_{uv}$. Entries $(A^r)_{aa}$, $(A^r)_{bb}$ and one-end sums at either site are unchanged under the corresponding flips by symmetry.

Count all oriented walks of length $d$ in the undirected comparability graph of $P$, allowing repeated vertices. This count is deck-reconstructible because each walk uses at most $d+1<n$ distinct points. For each proper induced type on $s$ points, count it across cards and divide by $n-s$, then multiply by the number of walks using every point of that type.

A quotient walk $i_0,\ldots,i_d$ lifts in exactly $\prod_{r=0}^d w_{i_r}$ ways. Expand each weight as $1+\mathbf1_{i_r=a}+\mathbf1_{i_r=b}$. A term with specified marked positions factors into one-end sums and entries of powers of $A$ between consecutive marks. By minimality of $d$, the only terms that can change on flipping $b$ require a transition from one marked site to the other over all $d$ steps. Those two terms mark just the endpoints in opposite orders. The total walk count therefore differs by $\pm2(S^d)_{uv}\ne0$. This distinguishes the two possible assignments and proves the claim.

Vanishing of all the tested signed walk entries is a limitation of this particular argument. It does not imply that the full decks agree.

## 4. Resolving some exact cancellations with trees

Suppose two active pairs $u,v$ have distance $D\ge2$ in $H$. For each shortest path, list the internal pair orbits in order. At each such orbit record the **minimum** of the two comparability degrees in the inflated order $P$. These labels are known before choosing the relative bit. A matching to an active pair contributes an extra one at one of the two sites and a complete relation contributes one at both. When $D\ge3$ the two active pairs have no common matching neighbor, so the minimum is independent of the choice. For $D=2$, use instead the common degree **before** either extra point was inserted, at each common matching neighbor.

**Degree-sequence test.** Group shortest paths by their internal label sequences, identifying a sequence with its reversal. If in any one group the sum of the products of matching signs is nonzero, the two blow-ups have different decks.

**Distance two.** Compare sums over points of a function $f$ of their degree. The full degree multiset comes directly from the deck. Only common matching neighbors can change the multiset. For a common neighbor of original degree $t$, doubling the two chosen points either puts both extra neighbors at one site or puts one at each site. The difference on switching is

$$
\pm\big(f(t+2)-2f(t+1)+f(t)\big),
$$

with sign given by the path product up to a common sign. We may prescribe these second differences arbitrarily on the relevant integers by recursion.

**Distances at least three.** Put $k=D-1$. Consider a path on $k$ vertices, called the spine, with extra leaves attached at each position. Count graph homomorphisms into the comparability graph of $P$. If position $j$ has $r_j$ leaves, the label at that position in the quotient-walk sum is multiplied by $w_i\deg_P(i)^{r_j}$, where $i$ is the image in $Q$ and $\deg_P(i)$ denotes the degree of a copy of $i$. Taking linear combinations allows a polynomial $f_j$ in place of the power. The count becomes

$$
\mathbf1^T M_1 A M_2 A\cdots A M_k\mathbf1,
\qquad (M_j)_{ii}=w_i f_j(\deg_P(i)).
$$

Here is why only shortest paths transmit the difference. Split the coordinate space into vectors constant on pairs and the span of the normalized differences $h_i/\sqrt2$. The matrix $A$ preserves these two spaces and acts on the second as $S$. In each pair block, a diagonal multiplier with entries $p,q$ acts in the constant/difference basis as a matrix with diagonal $(p+q)/2$ and off-diagonal $(p-q)/2$. Its off-diagonal parts can occur only at $u,v$ and their matching neighbors. These two closed neighborhoods are disjoint. Switching $b$ reverses the off-diagonal parts on the $v$ side and leaves all diagonal parts unchanged.

Every term begins and ends in the constant space. For it to change, one of its excursions into the difference space must connect the two neighborhoods. Within that space each step uses a matching. There are only $k-1=D-2$ steps, so the excursion must use all of them. The endpoints of the spine are therefore the first and last internal orbits of a shortest path, and intermediate multipliers are constant on their pairs. For a shortest path with labels $(t_1,\ldots,t_k)$ the contribution to the difference, up to a common overall sign, is its sign product times

$$
\Delta f_1(t_1)\, f_2(t_2)\cdots f_{k-1}(t_{k-1})\,\Delta f_k(t_k),
\qquad \Delta f(t)=f(t+1)-f(t),
$$

plus the contribution in the reverse direction. Indeed the endpoint off-diagonal entries each have a factor $1/2$, the two constant end vectors contribute a factor $2$, and subtraction of the switched term contributes another factor $2$. The matching signs at the two endpoints enter through the degree increments.

For each position $j$, let $m_j$ count the distinct labels occurring there in either direction. Interpolate the desired single-label indicator using degree at most $m_j-1$ at inner positions. At either end use degree at most $m_j$ since a polynomial of degree $s$ has a polynomial forward antidifference of degree at most $s+1$ over the rationals. Thus a nonzero sign sum is detected, with a factor of two for a palindromic label sequence. Each tree used has at most

$$
k+\sum_j(m_j-1)+2=2+\sum_j m_j\le 2+2(|H|-2)<n
$$

vertices, since each internal orbit appears at only one distance from $u$ and at its reflected position for the reverse direction. All counts are therefore deck-reconstructible by the same induced-type argument as for walks. This proves the test.

## 5. An extension and a parity obstruction

The small-orbit proof allows additional **odd-sized** orbits of arbitrary size, provided every weight on them is one. In fact a pair orbit and an odd orbit of size $s$ have either no comparisons or all comparisons in one direction. The bipartite incidence is biregular and its edge count is divisible by both $2$ and $s$, hence by $2s$. These extra orbits do not restrict the component flips and are invisible to pair differences. They can simply be included in the constant space in the walk and tree proofs. The orbit histograms from Section 1 recognize the weight hypothesis.

More generally, suppose all sites of weight greater than one lie on pair orbits, but inactive orbits have arbitrary size. Under the necessary multiplicity condition there are $e$ active pairs, each carrying one bit. Let $L\le\mathbb F_2^e$ be the subgroup of flips on the active pairs induced by $G$, allowing any action on the other orbits. If the retained deck fails to determine the assignment, **$L$ must be exactly the even-parity subspace**. Indeed the difference $h$ of two inequivalent bit strings lies outside $L$. Decrementing pair $i$ erases just its bit, so equality of those cards forces $h+\mathbf e_i\in L$ for every $i$. Adding any two of these vectors gives $\mathbf e_i+\mathbf e_j\in L$. These span the entire even-parity space, which has codimension one. Conversely if $L$ is that space, both bit-string orbits have identical retained decks. In that case only singleton deletions can distinguish the two candidates.

## 6. Checks and boundaries

Run `python3 -B twins.py`. [The script](twins.py) first tests the group-action calculation for cyclic and dihedral actions on two through six sites, and for even-parity pair flips on two, four and six sites. It includes weights 1 through 4 with at least two excess points. Across 3,001 assignment orbits counted within their respective tests, 17 repeated a previously observed retained deck. The script verifies the histogram inversion and checks the multiplicity obstruction on repeats. These group actions need not all be realized by twin-free posets.

For the following specific posets it checks the strict orders, twin-freeness of the quotients, their automorphism groups and equality of the retained decks.

* Matched chains of pairs of lengths one through eight with complete comparisons between nonconsecutive levels have two choices for the active endpoint bits. The first distinguishing walk count differs by two, with both signs tested.
* Two paths of equal length and opposite sign are arranged as a cycle of pair orbits, with singleton points distinguishing the routes. The ordinary walk test fails to see the relative bit because the signed paths cancel. The cycle admits a reflection exchanging the two paths, combined with sign switches fixing one endpoint sign and reversing the other, so every signed walk sum between the endpoints is zero. The script checks ordinary walk counts for the first few lengths. With path lengths 2, 3, 4 the respective tree counts are 486 versus 480, 1,446 versus 1,444, and 4,504 versus 4,502. The extra leaves distinguish the two routes.
* To see a separate limitation of the retained deck, take three levels $x_i,y_i,z_i$ indexed modulo three. Put $x_i<y_i<z_i$ and $x_i<z_{i+1}$ and close transitively. Only cyclic shifts act on the bottom orbit. Inflate the bottom points with weights $(1,2,3)$ or $(1,3,2)$, leaving all others single. The orders have 12 points each. Their retained decks agree because each decrement creates a repeated weight, so cyclic shifts can match the two assignments. The full decks differ. The directed tree statistic $\sum_{i<j}|{\downarrow}^{\circ} i|\,|{\downarrow}^{\circ} j|^2$, using strict lower sets and summing over comparable points of the inflated order, takes values 165 and 163. It counts maps from a five-vertex directed tree, hence is determined by the deck.

The examples show why discarding singleton deletions can lose information. The results above do not resolve cases with a single excess point, or the general problem of recovering assignments across larger orbits or completely cancelling paths.

## Context

The multiset formulation is related to [*Reconstructing under group actions*](https://math.unl.edu/faculty/Radcliffe/Group.pdf). The reduction here uses the actual multiplicities of point deletions and the order structure of the quotient. The December 8 follow-up search of [arXiv](https://export.arxiv.org/api/query?search_query=%28ti%3Areconstruct%2A+OR+abs%3Areconstructible%29+AND+%28ti%3Aposet%2A+OR+ti%3A%22ordered+sets%22+OR+ti%3Abipartite%29&max_results=100&sortBy=submittedDate&sortOrder=descending) again located [Cintioli](https://arxiv.org/abs/2610.12690) and [Schröder](https://arxiv.org/abs/2312.15135). The [Hexagon search for bipartite reconstruction](https://hexagonmath.org/api/v1/works?q=bipartite%20reconstruction&limit=100) yielded no records. Broader searches for poset, ordered sets and reconstruction gave 20, 1 and 62 records respectively, without a matching resolution. After an initial rate limit, a [more specific search for twin classes and reconstruction](https://export.arxiv.org/api/query?search_query=ti%3Areconstruction+AND+%28all%3A%22twin+vertices%22+OR+all%3A%22twin+classes%22+OR+all%3A%22twin-free%22%29&max_results=50&sortBy=submittedDate&sortOrder=descending) returned zero records. No priority claim is made.
