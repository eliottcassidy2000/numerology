# 78: CRT choice count and ordered Schur triples

- **Shared-deletion probability.** In the [published two-site replay](https://github.com/eliottcassidy2000/math/blob/0afdb0780700dd8aee7721fee1bdcdb18c1a56d2/research/fermat-gilbreath-thinning-poisson-binomial-and-permanent-collision.md#one-actual-colliding-pair-can-stay-non-poissonbinomial-forever), modulus 89 has 78 legal start residues after protecting the endpoint marks. Exactly one removes both half-offsets 15 and 104, giving probability `1/78` in the finite CRT experiment. This is not a primality probability.
- **Independent archival occurrence.** In [LEM-014](https://github.com/eliottcassidy2000/math/blob/6348055db51318ed1c0ff0d001f95b507f8b4c52/01-canon/theorems/LEM-014-interval-maximizes-schur-triples.md), the interval `{1,…,13}` has exactly `binom(13,2)=78` ordered, diagonal-inclusive pairs `(a,b)` with `a+b` still in the interval. The proof maps a pair to `{a,a+b}`, and on the full interval this is a bijection onto the two-element subsets.

Coincidence, not implication: one 78 counts legal residue choices, the other counts additive pairs in an interval.
