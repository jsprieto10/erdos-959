# The leading distance-multiplicity gap and the planar unit-distance function

Juan Sebastian Prieto · Research note for external review · 21 December 2026

**Provenance.** AI-generated argument and write-up, including contributions from AI research agents. No human verification or formal certification is claimed.

## 1. Result

For a finite planar point set $P$, let $f_P(d)$ be the number of **unordered** pairs at distance $d>0$, zero if absent. List its positive values in nonincreasing order $`a_1,a_2,\ldots`$, once per distance, retaining ties. Write

```math
U(n)=\max_{|P|=n} f_P(1),\qquad M(n)=\max_{|P|=n}(a_1-a_2),
```

requiring at least two distances in the second maximum. By scaling, $U(n)$ is also the largest possible $a_1$.

**Theorem.** For all sufficiently large $n$, with an absolute constant $c>0$,

```math
\frac{c\,U(n)}{(\log n)^{34}}\le M(n)\le U(n).
```

In particular the two functions have the same upper and lower power exponents: the difference of their logarithms divided by $\log n$ tends to zero. The upper inequality is immediate. This is a **partial** estimate for [Erdős 959](https://www.erdosproblems.com/959), not a determination up to constant factors. We use the modern maximum-gap formulation, as in [1, §1.3], not a claim about every maximizer of the unit-distance count.

The point of the lower bound is its comparison with the *unknown extremal function*, not the existence of a fixed power gain over linear. For example, [2, Theorem 1] gives $U(n)\gg n^{1.014114}$ for arbitrarily large $n$, hence $M(n)\ge n^{1.014}$ for arbitrarily large $n$. For every sufficiently large $N$, [2, Remark 13] gives some $m\le N$ with $U(m)/m\gg N^{0.014114/2}$. Taking $\lfloor N/m\rfloor$ disjoint copies and padding gives $U(N)\gg N^{1.007057}$, hence $M(N)\ge N^{1.007}$. These numerical corollaries alone use [2]. Prior work includes [1, Theorem 1.9] and the announcements in [3], notably [4] for a fixed power gain at every large cardinality by an arithmetic construction.

**Idea.** Mix rescaled subsets of one configuration. If no mixture gives a gap, minimax provides a common distribution of competing ratios. A lazy multiplicative walk with those steps must keep landing on frequent distances. Testing subsets shows that the endpoints at the last step must witness many earlier scales, forbidding appreciable mass on very small ratios. Meanwhile, the limited number of distances forces a single algebraic test to detect many of the ratios. We implement that test by correlated selection on pairs of grid cells. The small-ratio estimate is essential because correlations *within* a cell are uncontrolled.

## 2. The finite game

Fix a set $P$ of $m$ distinct points, write $D$ for its positive distances, $F=\max f_P$, and $L=\lceil\log_2 m\rceil$. Assume $m$ sufficiently large. Let $`R=(D/D)\setminus\{1\}`$, where $D/D$ denotes all ratios of two elements. Put $\gamma=L^{-11}$.

**Mixing lemma.** There is a probability distribution on $(d,S)\in D\times 2^P$ for which

```math
\mathbb E[f_S(d)-f_S(rd)]\ge\gamma F\qquad(r\in R).
```

Suppose not. By finite minimax, there is a probability law $\mu$ on $R$ such that for every $d\in D$ and $S\subseteq P$,

```math
f_S(d)\le \mathbb E_{r\sim\mu} f_S(dr)+\gamma F. \qquad\text{(1)}
```

This extends to every $d>0$ since the left side vanishes outside $D$. It also holds for the lazy law $\nu=(\delta_1+\mu)/2$ and for weighted counts $f_w$ with pair weight $`w_xw_y`$, $0\le w_x\le1$, by independent selection. Start at $d_0$ with $`f_P(d_0)=F`$, and take independent multiplicative steps of law $\nu$ to obtain $d_j$. Iterating (1) yields

```math
\mathbb E f_P(d_j)\ge(1-j\gamma)F,\qquad \Pr(d_j\notin D)\le j\gamma. \qquad\text{(2)}
```

## 3. One endpoint must witness many scales

Write $`p_d(x)=\deg_d(x)/(2F)`$, a subprobability measure on $P$ of mass $f_P(d)/F$. With closed balls, define

```math
B_d=\{x\in P: |P\cap B(x,2d)|\ge 2|P\cap B(x,d/4)|\}.
```

For each $d$-pair the two small balls are disjoint and lie in both large balls, so at least one endpoint belongs to $B_d$. Thus $`p_d(B_d)\ge f_P(d)/(2F)`$. For any fixed $x$, at most $4L$ bins $[2^b,2^{b+1})$, $b\in\mathbb Z$, can contain a $d$ with $x\in B_d$. Indeed, separate bins by their index modulo four. Successive witnessing radii in one class have ratio greater than eight, so the point count doubles at each occurrence.

Let $T=L^{10}$. For $`0\le j\lt T`$, freeze the walk through time $j$ and set $`h=1_{P\setminus B_{d_j}}`$, $w=1-\epsilon h$, $\epsilon=1/8$. For *this fixed* $h$,

```math
f_w(s)=f_P(s)-2\epsilon F p_s(h)+\epsilon^2 f_h(s),
```

where $`p_s(h)=\sum_x p_s(x)h(x)`$. Iterate (1) conditionally from $j$ to $T$ with these weights and then average. Since $0\le f_h\le F$, $`\mathbb E[f_P(d_T)-f_P(d_j)]\le j\gamma F`$ and $`p_{d_j}(h)\le1/2`$, we get

```math
\mathbb E p_{d_T}(h)\le 1/2+(T\gamma+\epsilon^2)/(2\epsilon).
```

Subtracting from the expected terminal mass $\ge1-T\gamma$ gives $`\mathbb E p_{d_T}(B_{d_j})\ge 7/16-5/L\ge1/3`$ for large $L$. Sample one terminal point conditionally on the entire path from $`p_{d_T}`$, putting missing mass at a cemetery point in no $B_d$. It witnesses an expected fraction at least $1/3$ of the first $T$ times. If $b_i$ is the fraction of those times in bin $i$, the witnessed fraction on each path is at most $`(4L\sum_i b_i^2)^{1/2}`$ by Cauchy–Schwarz. Taking expectations and applying Jensen gives

```math
\mathbb E\sum_i b_i^2\ge 1/(36L). \qquad\text{(3)}
```

Put $`\delta=\mu\{r\lt 1/8\}`$. For two times separated by $k\ge1$, a common bin implies that their log base two difference has magnitude less than one. Realize each step by drawing $r$ from $\mu$ and independently keeping it with probability $1/2$, otherwise using $1$. Condition on all proposals and the coins except those of the $J$ proposals below $1/8$ in the intervening steps. Admissible subsets of these $J$ proposals form an antichain: each extra proposal decreases the sum by more than three. By Sperner's theorem their probability is at most $2^{-J}\binom{J}{\lfloor J/2\rfloor}\ll(J+1)^{-1/2}$. Here $J$ is binomial with parameters $k,\delta$; by Cauchy–Schwarz and $\mathbb E(1+J)^{-1}=[1-(1-\delta)^{k+1}]/[(k+1)\delta]$, this gives $O((k\delta)^{-1/2})$ if $\delta>0$. Summing over ordered pairs of times,

$$
1/(36L)\le 1/T+O((T\delta)^{-1/2}),\qquad \delta=O(L^{-8}). \qquad\text{(4)}
$$

## 4. A common algebraic test

Identify the plane with $\mathbb C$, label the points $z_i$, and put $`w_i=\overline{z_i}`$. Work in the field $K$ generated over $\mathbb Q$ by these two lists. Squared distances belong to $K$ since they are $`(z_i-z_j)(w_i-w_j)`$. Use either a complex field embedding $\sigma:K\to\mathbb C$ or an additive valuation $v$ into a totally ordered abelian group, with $v(ab)=v(a)+v(b)$ and $v(a+b)\ge\min(v(a),v(b))$ when defined.

For every $a=r^2$, $r\in R$, some such test has $|\sigma(a)-1|\ge1$ or $v(a)\ne0$. Indeed, if $a$ is an algebraic integer, the nonzero integer norm of $a-1$ in $\mathbb Q(a)$ gives such a conjugate. Extend the embedding to $K$ using a transcendence basis and algebraic closedness of $\mathbb C$ (there are enough algebraically independent complex numbers as $K$ is finitely generated). Otherwise $a^{-1}$ is a nonunit in $\mathbb Z[a^{-1}]$, since expressing $a$ as a polynomial in $a^{-1}$ would give a monic equation. Localize at a maximal ideal containing $a^{-1}$ and take a dominating valuation ring in $K$ by [5]. Its valuation has $v(a^{-1})>0$.

Set $k=10L$, $\eta=1/(100k)$. Say a test **detects** $r$ if $|\sigma(r^2)-1|\ge\eta$ or, in the valuation case, $v(r^2)\ne0$. We claim a single test detects $\mu$-mass at least $1/(100k)$. Otherwise fix a separating test at the original threshold one for each possible proposal before drawing $k$ independent proposals $r_i$ of law $\mu$. The expected number of pairs $`i\lt j`$ in which the test of $i$ detects $r_j$ is at most $k/200$. With probability at least $0.99$ we can discard at most $k/2$ indices to remove all such pairs, by Markov's inequality and discarding the later index of each bad pair. These deletions depend only on proposals, not coins.

All subset products among the remaining indices are distinct. Otherwise take the earliest differing index in two equal products and square the equality. Its valuation cannot be cancelled by later factors. For a complex test, its image would have to be a product of at most $k$ later images or inverses, each within $2\eta$ of one. That product lies within $`(1+2\eta)^k-1\lt 1`$ of one, again impossible. Now condition on the proposals and all discarded coins. The lazy walk endpoint $d_k$ is uniform on at least $2^{k/2}$ values on the good event. Thus $\Pr(d_k\in D)\le0.01+m^2 2^{-k/2}$, contradicting (2). This proves the claim.

## 5. Bounded rectangular factors

We need a matrix representation, not a positive-definite kernel. A complex matrix has **cost at most $C$** if its entries are $`C\mathbb E[A_i B_j]`$ for jointly random lists with $`|A_i|,|B_j|\le1`$. This class is closed for fixed $C$ by compactness of the convex hull in finite dimensions. Costs add under sums (mix representations), multiply under entrywise products (use independent draws), and are unchanged as upper bounds by restriction or multiplication by bounded row and column factors of modulus at most one. Matrices on disjoint diagonal blocks with zeros elsewhere cost at most the maximum block cost: give both factors in each block a common independent fair sign. The same holds for rectangles with mutually disjoint row supports and mutually disjoint column supports. Taking real parts gives **real** factors at cost at most $2C$, by splitting real and imaginary parts.

**Complex differences.** For at most $m$ distinct complex numbers $u_i$, the following matrices, set to zero at equality, have costs $O(L^2)$ uniformly for real $s$ with $|s|\le1/2$:

```math
|u_i-u_j|^{\mathrm i s},\qquad (u_i-u_j)/|u_i-u_j|.
```

First, any comparison matrix $`1_{a_i\le b_j}`$ for real lists costs $O(L)$. Sort the combined list, putting row labels first at ties (last for strict inequality). Bisect recursively. At each depth take the rectangles with row in the left half and column in the right half of the same node. They cost at most one together, and every true comparison occurs once.

For distinct real $u_i$, bisect the sorted list recursively. Across one split with separating number $h$, the absolute difference is $a+b$ with $a=h-u_i>0$, $b=u_j-h>0$ for left row and right column. On $a\ge b$ write $(a+b)^{\mathrm i s}=a^{\mathrm i s} H(b/a)$, $H(t)=(1+t)^{\mathrm i s}$. Including its mask, the bracket is

```math
H(1)1_{b\le a}-\int_0^1 H'(t)1_{b\le ta}\,dt.
```

It costs $O(L)$ because $\int_0^1|H'|\le |s|\log 2$. Use the strict version for $b>a$, interchanging variables, and transpose for the opposite rectangle. Combining across nodes at each depth and adding depths gives $O(L^2)$.

For complex differences project onto the real line by $u\mapsto\Re(e^{-\mathrm i\theta}u)$ with uniform $\theta$. Ties between distinct points occur on a null set. Averaging the real imaginary-power matrix gives the desired matrix times $\mathbb E|\cos\theta|^{\mathrm i s}$, whose modulus is at least $1-|s|\log 2>1/2$ by the classical log-cosine integral (also obtained by doubling the angle in the log-sine integral). Averaging the sign of the projected difference times $e^{\mathrm i\theta}$ gives $2/\pi$ times its complex direction, and the sign costs $O(L)$ by comparisons.

**Valued differences.** For distinct $u_i\in K$ and any modulus-one function $g$ of valuation, $`g(v(u_i-u_j))`$ off the diagonal, zero on it, costs $O(L)$. Form a tree on these leaves: within each nonsingleton node split by the equivalence relation that two leaves coincide or their difference has valuation strictly above the minimum among distinct pairs in the node. The ultrametric inequality makes this transitive. Across children the value is constant, and each outside leaf has constant value to all leaves of the node by considering their first separating ancestor. Choose a deepest node containing more than half the leaves. Its children and the outside are groups of size at most half. Between distinct children the constant costs at most two (the all-ones mask minus the same-child mask); between the node and outside each direction costs one, by dependence only on the outside leaf. Recurse on the groups, rebuilding the tree on each group. This proves the bound by the disjoint block rule.

## 6. Turning detection into extra pairs

Normalize by the original $d_0$ and write $`r_{ij}=|z_i-z_j|/d_0`$. The test of §4 gives a real matrix $`H_{ij}=H(r_{ij})`$ off the diagonal, with real factors of cost $C\ll L^4$, such that

$$
H(1)=1,\quad -1\le H(r)\le1,\quad H(r)\le1-c_0 L^{-2}\quad\text{if detected}, \qquad\text{(5)}
$$

for an absolute $c_0>0$. We may enlarge $C$ to a fixed constant times $L^4$.

For an embedding put $a=\sigma(r^2)$ and use the average of $\Re(a/|a|)$ and $\mathbb E_s\cos(s\log |a|)$, with $s$ uniform on $[-1/2,1/2]$. The latter is $\sin(t/2)/(t/2)$ at $t=\log|a|$, interpreted continuously. Its deficit from one is $\gg\min(t^2,1)$ by Taylor expansion, strict inequality off zero and decay. The first deficit is $|a/|a|-1|^2/2$. Since $|a-1|\le |a/|a|-1|+|e^t-1|$, detection forces either $|a/|a|-1|\ge\eta/2$ or $|t|\ge\eta/(2e)$, giving (5). Multiply §5 representations for the two lists $\sigma(z_i)$ and $\sigma(w_i)$ and take real parts. The direction and power products use respective scalar factors $|b|/b$ and $|b|^{-\mathrm i s}$ for $b=\sigma(d_0^2)$. Both products cost $O(L^4)$ even after averaging, by closed convexity. No commutation with conjugation is needed.

For a valuation take $H(r)=1_{v(r^2)=0}$. The subgroup generated by the finitely many valuations of the two lists of differences and $d_0^2$ is finitely generated torsion-free abelian, hence free. Assign independent uniform phases to a basis and extend multiplicatively to a character $\chi$. Its mean is zero on nonzero elements. Multiply the two valued difference matrices with $g=\chi$, divide by $\chi(v(d_0^2))$, and average. This also gives (5); only ratios present at normalization $d_0$ need matrix entries.

Partition the original plane into half-open squares of side $d_0/16$. Join two occupied cells if some $d_0$-pair runs between them. The maximum degree is absolutely bounded by the grid spacing; there are no loops. Greedily edge-colour with a fixed absolute number $B$ of colours greater than twice this bound. Choose one colour uniformly. For each matched cell pair independently draw real factors $`A_i,B_j`$ for the corresponding rectangle of $H$ (order the cells arbitrarily), and an independent common fair sign $\xi$. Retain each point independently conditional on these data, with probabilities $(1+\xi A_i)/2$ on one side and $(1+\xi B_j)/2$ on the other. Use probability $1/2$ for unmatched cells.

For points in distinct cells the resulting inclusion probability for the pair is

```math
1/4+\lambda H(r_{ij})1_{\text{cells adjacent}},\qquad \lambda=1/(4BC)\gg L^{-4}.
```

Indeed unmatched pairs of cells have no shared sign when they are not matched to each other. Thus every target pair has probability $p=1/4+\lambda$. For $r\ge1/8$ the two cells are necessarily distinct since $`\sqrt2/16\lt 1/8`$. Pair probability is at most $p$ and at most $p-c_0\lambda L^{-2}$ for detected ratios, decreasing $c_0$ if necessary. For $`r\lt 1/8`$ we use only the bound one.

The target count in expectation is $pF$. Each rival count has at most $F$ terms. By (4), (5) and §4, the expected difference against $\mu$, divided by $F$, is at least

$$
c_0\lambda L^{-2}\big(1/(100k)-\delta\big)-\delta \gg L^{-7}.
$$

This contradicts (1) for large $L$ because $\gamma=L^{-11}$. The mixing lemma follows.

## 7. Returning to exactly n points

Take $b=\lceil100(1+\log_2 n)^{23}\rceil$, $m=\lfloor n/b\rfloor$, and a unit-distance extremizer on $m$ points, so $F=U(m)$. Draw $b$ independent rows of the mixing lemma. For any fixed rival the differences divided by $F$ lie in $[-1,1]$. Hoeffding's inequality bounds the probability that their average is below $\gamma/2$ by $\exp(-b\gamma^2/8)$. Since $|R|\le m^4$ and $b\gamma^2/8\ge12.5(1+\log_2 n)>4\log m$, some outcome succeeds simultaneously for all rivals.

Scale each chosen subset by $1/d$ for its row and take the union after generic rigid motions, then add singleton blocks to reach $n$. All cross-block distances can be made new and pairwise different. To see this, add blocks successively. For a new block rotated by $Q$, the offsets $Qx-y$ for its points $x$ and old points $y$ are distinct after excluding finitely many angles. Translation then avoids finitely many points, perpendicular bisectors and circles; forbid $1$, every prescribed within-block distance of *all* blocks, and all lengths already created, including earlier cross-block lengths. This also justifies padding.

All nonunit internal distances lie in $R$. Thus the unit count beats each such count by at least $b\gamma F/2$ and beats every fresh count by at least $b\gamma F/2-1$. This is a positive gap for large $n$ since $U(m)\ge m-1$; two distinct distances necessarily exist. Finally a uniform $m$-subset of an $n$-point extremizer shows

$$
U(m)\ge\frac{m(m-1)}{n(n-1)}U(n)\gg b^{-2}U(n).
$$

Hence $M(n)\gg \gamma U(n)/b\gg U(n)/(\log n)^{34}$, as claimed. No numerical experiment enters the proof.

## References

1. F. C. Clemen, A. Dumitrescu and D. Liu, [On multiplicities of interpoint distances](https://arxiv.org/abs/2505.04283), v5, §1.3.
2. W. Sawin, [An explicit lower bound for the unit distance problem](https://arxiv.org/abs/2605.20579), v1, Theorem 1 and Remark 13.
3. [Archived claims for problem 959](https://www.erdosproblems.com/forum/thread/959/proof-claims), including C. Snyder's earlier bound with a vanishing exponent gain.
4. T. Xeff, [A Polynomial Distance-Multiplicity Gap for Every Large Cardinality](https://theofilxeff.github.io/Erdos_959.pdf), 30 July 2026, Theorem 1.1.
5. The Stacks Project, [Lemma 10.50.2](https://stacks.math.columbia.edu/tag/00IA) and [§10.50](https://stacks.math.columbia.edu/tag/00I8), domination by a valuation ring and its ordered value group.
