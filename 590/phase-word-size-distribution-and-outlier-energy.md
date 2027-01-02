# 590: distinct visited sets versus a sum of squared multiplicities

The [eighth-arc quotient](https://github.com/eliottcassidy2000/each-problem/commit/183539f91008ef60719e8afdd9d664cbbe21857d) records **590** sets of partitions, before passing to the inclusion-maximal ones. The [maximal-support count](https://github.com/eliottcassidy2000/numerology/commit/873451a3fd6c3f93dffba97c1a8b94c1e20d3475) is a different read of that family. Here is the full size profile, including nonmaximal supports:

| size | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|
| distinct supports | 9 | 43 | 146 | 195 | 131 | 56 | 10 |

Replay: enumerate the 8^7 words with final letter zero (bin rotation). Initialize the eight counts by placing letter j in bin j+1 modulo eight. Before each transfer j+1 → j record the sorted count vector. Deduplicate within each word, then deduplicate the sets across words. The row totals 590; the mode is five.

In [the archive’s block-plus-outlier example](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L23147-L23147), take A = {0,…,9} ∪ {D} with D ≥ 19. Let r(d) count ordered pairs in A with difference d. Then

    Σ_{d ≠ 0} r(d)² = 2(1² + … + 9²) + 20 = 590.

Indeed the ten new positive differences start at D−9 ≥ 10, outside the original range, and each has multiplicity one. The cutoff matters: D=18 overlaps once in each sign at 9, increasing the total to 594.

This is a numerical coincidence. The first operation deliberately removes repeated visits; the energy counts ordered collisions, retaining multiplicity.
