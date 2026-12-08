# Literature checks, 8 December 2026

The scope is the eight questions on p. 103 of [Ivan Rival, *Order* 1 (1984), 103–105](https://doi.org/10.1007/BF00396277), numbered by position. The [publisher's first-page scan](https://page-one.springer.com/pdf/preview/10.1007/BF00396277) shows the original list. The notes treat questions 1, 2, 4, 6, 7 and 8. The matching problem, number 5, was answered by [Kung in 1985](https://doi.org/10.1007/BF00334848).

## arXiv

The following searches used the public Atom API, sorted by submission date with a limit of 100. The links repeat the searches and may yield different results later. Counts include irrelevant hits. We screened metadata for relevance and examined selected papers. The searches do not establish priority.

| Topics | Records | Findings |
|---|---:|---|
| [Posets and fixed points](https://export.arxiv.org/api/query?search_query=%28all%3Aposets+OR+all%3Aposet%29+AND+%28all%3A%22fixed+point+property%22+OR+all%3A%22fixed-point+property%22+OR+all%3A%22fixed+points+and+products%22%29&max_results=100&sortBy=submittedDate&sortOrder=descending) | 11 | [Extremal points](https://arxiv.org/abs/2107.03122) and [neighboring orders](https://arxiv.org/abs/2109.09431) address structural issues. A separate search located [recent work on width-three retracts](https://arxiv.org/abs/2510.05640). For the product question the main benchmarks are [Niederle](https://doi.org/10.2478/s12175-007-0025-4) and [Schröder, §8](https://doi.org/10.1007/s40065-012-0049-7). |
| [Reconstruction and removable pairs](https://export.arxiv.org/api/query?search_query=all%3A%22removable+pair%22+OR+%28ti%3Areconstruction+AND+%28ti%3A%22ordered+sets%22+OR+ti%3Aposets%29%29&max_results=100&sortBy=submittedDate&sortOrder=descending) | 24 | [Cintioli, October 2026](https://arxiv.org/abs/2610.12690v1) addresses width three. Two-level posets may have arbitrarily large width. The [fractional pair theorem](https://arxiv.org/abs/1312.7332) does not settle ordinary dimension. |
| [Cover graphs, orientation and recognition](https://export.arxiv.org/api/query?search_query=all%3A%22cover+graphs%22+AND+%28all%3Arecognition+OR+all%3Aorientation+OR+all%3Acharacterization%29&max_results=100&sortBy=submittedDate&sortOrder=descending) | 92 | Many matches concern matching-covered graphs. [Dependent arcs](https://arxiv.org/abs/1202.6461) are relevant to the Hasse orientation criterion. The classical [complexity proof](https://cmuc.karlin.mff.cuni.cz/pdf/cmuc9502/nesetril.pdf) addresses the general decision problem. |
| [Dedekind numbers](https://export.arxiv.org/api/query?search_query=all%3A%22Dedekind+numbers%22+OR+all%3A%22Dedekind+number%22&max_results=100&sortBy=submittedDate&sortOrder=descending) | 17 | [November 2026 congruences](https://arxiv.org/abs/2611.13887v1) are the starting point. [July 2026 estimates](https://arxiv.org/abs/2607.08446) differ in purpose from the [exact ninth number](https://arxiv.org/abs/2304.03039). |

## Hexagon

We also queried the [public Hexagon catalogue](https://hexagonmath.org/) directly. The [poset query](https://hexagonmath.org/api/v1/works?q=poset&limit=100) returned 20 records. One [December paper on ellipse orders](https://hexagonmath.org/abs/2612.00626) concerns representability in dimension four. It does not answer the pair-deletion question. Searches for [removable pair](https://hexagonmath.org/api/v1/works?q=removable%20pair&limit=100), [poset reconstruction](https://hexagonmath.org/api/v1/works?q=poset%20reconstruction&limit=100), [fixed point property](https://hexagonmath.org/api/v1/works?q=fixed%20point%20property&limit=100) and [Dedekind number](https://hexagonmath.org/api/v1/works?q=Dedekind%20number&limit=100) returned zero entries each.

The broader [Dedekind](https://hexagonmath.org/api/v1/works?q=Dedekind&limit=100) query returned 22 records, largely in number theory. The [cover graph](https://hexagonmath.org/api/v1/works?q=cover%20graph&limit=100) query returned three records, including two on prime divisibility. Other terms checked included Boolean lattice, monotone Boolean, isotone, Hasse diagram and poset dimension. We found no direct resolution of the outstanding general questions among the records screened. Exact phrases can miss papers using other terminology or work outside these catalogues.

## Second pass on 8 December

The direct arXiv searches for fixed points, reconstruction and removable
pairs, and Dedekind numbers again gave 11, 24 and 17 records, respectively.
The cover-graph API repeat was rate-limited (HTTP 429). We retained the
earlier set of 92 and supplemented it with targeted web searches for
Hasse orientations, dependent arcs and cycle criteria. The earlier count
is not a fresh API result. For the section automaton we checked
[Frank a Campo, version 4, §§4–5](https://arxiv.org/abs/2510.05640v4),
in particular the encoding of horizon-two sections. For the new
congruences we checked the three starting residues against the
[November preprint](https://arxiv.org/abs/2611.13887v1). Its results
modulo 5 and, where applicable, 7 enter the combined moduli.

The repeat Hexagon searches included poset, partially ordered sets,
order reconstruction, removable pair, fixed point property, cover graph,
monotone Boolean, antichains, Sperner families and Dedekind. Additional
searches for [minimal automorphic](https://hexagonmath.org/api/v1/works?q=minimal%20automorphic&limit=100),
[crown stack](https://hexagonmath.org/api/v1/works?q=crown%20stack&limit=100),
[nice sections](https://hexagonmath.org/api/v1/works?q=nice%20sections&limit=100)
and [Dedekind numbers](https://hexagonmath.org/api/v1/works?q=Dedekind%20numbers&limit=100)
returned no entries. The [Hasse diagram](https://hexagonmath.org/api/v1/works?q=Hasse%20diagram&limit=100)
search returned one record on Kazhdan–Lusztig polynomials.
We found no general solution in this follow-up. This statement is
limited to the searches described above. See also the source notes in
[reconstruction](../reconstruction/twins.md) and
[removable pairs](../removable-pairs/second-pass.md).
