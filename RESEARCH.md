# Research log: Erdős 959

## Current state — 2026-12-21

**Partial result for external review.** [Full argument](PROOF.md): the leading multiplicity gap M(n) and the planar unit-distance function U(n) agree up to a factor O((log n)^34). The precise asymptotic order remains unresolved. Only the numerical corollaries depend on the unit-distance lower bounds. Reproducible tests: [finite game](check_mixture.py), [earlier sign experiments](experiment.py). Entries below trace the research chronologically; provisional goals there are superseded by this summary.

## Question and status

For an n-element subset A of the real plane count **unordered** pairs at each distinct positive Euclidean distance. Sort the counts in nonincreasing order a₁,…,aₖ, retaining ties. Estimate M(n) = max (a₁−a₂), over sets with at least two distances. The target is the order of growth, not just superlinearity. The further question asks for analogous gaps at rank r.

- [Bloom, 959](https://www.erdosproblems.com/959), [Erdős Problem a Day](https://erdosproblemaday.com/problem/959), [community record](https://github.com/teorth/erdosproblems/blob/7525dcb9f1d9f40a42aee188498dee783cf15984/data/problems.yaml), [formal target](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/959.lean). Both trackers mark it open. Other candidates screened included 776, where Bloom links a claim to a complete solution, and 1041, with a formal result. Neither selected.
- [Clemen–Dumitrescu–Liu](https://arxiv.org/abs/2505.04283), §1.3: distinguishes the reformulation from the original ambiguous 1984 wording. Theorem 1.9 prescribes r distances with gap Ω(n log n / r) for r ≤ log n. Problem 1.11 asks for n to the power 1+c/log log n at rank one.
- [Archived claims](https://www.erdosproblems.com/forum/thread/959/proof-claims): Snyder reports a Lean proof of the 1+c/log log n bound and Xeff reports a fixed positive exponent gain using a special arithmetic construction. Neither abstract claims matching bounds. No priority claim for a polynomial improvement over linear.
- [Sawin](https://arxiv.org/abs/2605.20579), Theorem 1 and Remark 13: unit distance lower bounds, not gap estimates. Distinguish arbitrarily large n from all large n.

## Working approach

Write U(n) for the maximal unit distance count. Scaling gives M(n) ≤ U(n). A large U by itself does not rule out ties; independent subsampling treats all distances alike in expectation. Try a **universal** comparison rather than tuning the arithmetic example. Orient the top distance graph with bounded outdegree, correlate signs along its edges, then place the two sign classes far apart. For other distances exploit the intersection bound for two circles to control all errors simultaneously.

Next: derive high moment bounds for the competitors (large indegrees prevent a naive bounded differences proof), test the sign procedure by exact enumeration on small grids, and investigate how much of U can be retained.

## First candidate: a universal transfer inequality

- Read [Xeff's manuscript](https://theofilxeff.github.io/Erdos_959.pdf), especially Theorem 1.1 and Proposition 4.1. It is a special construction, not a comparison with U(n). Aim for M(n) ≥ c √(n U(n)), hence a fixed explicit power via Sawin and a comparison valid regardless of subsequent improvements to U.
- Failed shortcut: take two rescaled copies, aligning opposite ends of a high-frequency interval. A profile on a geometric progression with multiplicities decreasing very slowly in the log coordinate defeats this as a sequence argument. It is not known here whether such a profile is geometrically possible at the extremum.
- Direct independent signs give zero expected signed sum on every shell. Instead use sine-biased independent signs conditioned on a directed local Gaussian field. It has positive covariance of order 1/√D on the target (D = U(n)/n), and O(1/D) on nonedges. Expectations alone do not control the maximum of the rivals. Naive bounded differences also loses control of vertices with many incoming edges.
- New route: expand the even moments of each rival score, clustering edge positions sharing a point or linked by a unit pair. A linked child costs O(n) choices by circle intersection. A component containing any equality can be rooted at its equal pair with O(n²) choices. In components without equality, extract factors from the joint sine expectation via Gaussian characteristic functions and row sums. A rooted forest count should yield an L^q bound O(qn) for q up to √D.
- Next: verify the counting constants, check small witnesses and obstruction examples, explore if the square-root loss can be removed, then request adversarial review.

## Stronger route: a polylogarithmic comparison

The exact 4 by 4 grid experiment finds a signed separation changing a 24–24 tie to 20–8. This is evidence only. The preliminary square-root route is set aside in favour of a stronger approach.

- A collaborator agent suggested field embeddings of squared distances, scale doubling by separated ratios, and a local grid to implement rectangular correlations. Direct application fails: a pair within a cell may be positively correlated regardless of the desired value of the kernel. Such pairs could beat the intended winner.
- New approach: minimax over ratios against *all* choices of base distance and subsets. If this fails, a single step distribution μ preserves counts approximately under multiplicative iteration. Near maximality lets us test weights close to 1 to transport endpoint mass to a common terminal time. Each point is exceptional at few scales by ball doubling. Consequently μ must put extremely little mass at small or large ratios. This resolves the within-cell obstruction if quantified.
- Finally select O(log n) ratios from μ: if no embedding catches appreciable mass, their subset products are distinct, yet almost all such products must be actual distance ratios. Use the detecting embedding in the grid. Next: establish all estimates and the finite matrix representation, then adversarial review. This would compare M and U up to polylogarithms, not necessarily constants.

## Resolution of the technical obstacles

- A fixed terminal endpoint witnesses, on average, at least a third of all earlier times. Each point can witness only 4L dyadic bins for L = ceiling(log₂ m). Conditioning on the proposals of the lazy walk, Sperner's theorem shows small-ratio probability O(L⁻⁸). This is smaller than the gain Ω(L⁻⁷) supplied by the matching sampler. No stationarity assumption is made.
- A detecting embedding or valuation must catch appreciable mass: otherwise many independent lazy coins would yield distinct products, too many for the distance set. The real projection identities and the tree of valuation classes keep the two coordinate factors within a polylogarithmic cost.
- Sampling rows of the game requires order (log n)^23 copies at the chosen tolerance. Using a smaller extremizer ultimately costs a factor of that order after summing over copies. This and the mixing loss (log n)^11 are actual barriers to deducing a constant-factor comparison by this proof, not evidence that such a comparison is false.
- The exact two-row test uses all 48 nonunit squared ratios of a 4 × 4 grid. It yields a 32-point integer realization with counts 48 and 30 and 256 distinct fresh cross-block lengths. Neither this example nor the earlier 16-point search proves optimality for arbitrary sets.

## Next mathematical step

Investigate whether the finite game's value stays bounded below by a fixed fraction of F on unit-distance extremizers, and whether a bounded number of rows can witness that simultaneously against every column. Both improvements together would remove the loss in the comparison. Even the comparison up to constants would not determine an explicit growth rate for U(n). No such strengthening is claimed.

## Adversarial review — 2026-12-21

Three separate AI referees were given the manuscript without a verdict. They checked the proof, including the endpoint conditioning and antichain bound, the ambient-field lemma and the non-PSD matrix representation, the random cell construction and the simultaneous approximation/placement step. One also checked the literature and scope. None reported an outstanding mathematical objection. No human peer review or formal verification is implied, and the search does not certify priority.

Clarifications incorporated: the explicit 7/16 − 5/L terminal estimate; the pathwise Cauchy–Schwarz bound; choosing tests before sampling and deleting proposals independently of coins; real Fourier parameters; the first separating ancestor in the valuation tree; normalization of both complex factors and the triangle inequality behind detection; explicit union bound and avoidance of all earlier cross lengths. The corollaries use the two different quantifiers in Sawin's Theorem 1 and Remark 13. The arithmetic construction itself is an external input only for those corollaries.

## Submission

Erdős Problem a Day acknowledged the complete text of [PROOF.md](PROOF.md) as a **partial** submission on 21 December 2026, receipt `BGE48N`. The site put it in the review queue. This is not an acceptance or external verification. The form text matched the manuscript byte-for-byte (SHA-256 `cb339c155c506dc81db9b185658b2514a46d3443bae60107f564c32b519c31d6`). The form disclosed AI involvement and contained no claim of human verification. [Conditional publication URL](https://erdosproblemaday.com/submission/bge48n), available only if published. Follow up on the verdict before claiming external validation.
