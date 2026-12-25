# The leading distance-multiplicity gap

A partial result for [Erdős problem 959](https://www.erdosproblems.com/959). Prepared for consideration under the name Juan Sebastian Prieto; the argument, experiments and draft were produced by AI agents, not certified by a human referee or proof assistant.

[Read the mathematical note](PROOF.md) · [Research log and scope](RESEARCH.md)

Let U(n) be the largest possible number of unordered unit-distance pairs on n points in the Euclidean plane. Let M(n) maximize the gap between the two highest distance multiplicities (a tie gives zero). The note proposes that, for large n,

```math
c\,U(n)/(\log n)^{34} \le M(n) \le U(n)
```

for an absolute positive c. This transfers power exponents, not constant factors. No assertion is made about a gap in every unit-distance extremizer. Previous polynomial lower bounds for M are not claimed as new.

## Reproducing the experiments

Use standard Python 3.10 or newer with assertions enabled. No downloads, file inputs or third-party modules. Run from this directory:

```sh
python3 -I check_mixture.py
python3 -I experiment.py
```

- [check_mixture.py](check_mixture.py) checks the finite game on a 4 × 4 grid using exact squared ratios. Two whole-grid rows tied individually produce a 32-point integer example with leading counts 48 and 30. It checks every cross-block distance separately and tests the doubling witnesses of §3 on three sets.
- [experiment.py](experiment.py) records an earlier, different strategy: exhaustively partition a 4 × 4 grid into two sign classes (up to global sign reversal), check an integer realization, and compare independent with correlated selection using a fixed seed. The optimum reported is only for this finite family and a fixed target. The Monte Carlo part is illustrative, not a certificate. Small floating-point and random-stream differences across Python versions are possible.

The asymptotic theorem is entirely noncomputational. The examples do not verify its quantifiers.
