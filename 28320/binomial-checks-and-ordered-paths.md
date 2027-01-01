# 28320: sweep length versus one cell of a two-dimensional histogram

The [torsion-depth peak check](https://github.com/eliottcassidy2000/each-problem/commit/d2161af62252383a1ed1f5948fa728f896eb1fae) tests d=1,...,80 and m=1,...,8d+30. The loop executes 8·80·81/2+30·80=28320 comparisons. The proof is separate from that verification range.

The earlier [ascending-succession ledger](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/05-knowledge/results/ascending_successions_s115.out) has 28320 compatible ordered pairs of six-label paths with exactly two shared arcs, exactly one ascending. Independent check: take every ordered pair of permutations, discard if one uses an arc opposite to an arc of the other, then tally the number of ascending arcs among two shared arcs. The three bins are 11760, 28320, 11760, out of 222480 compatible pairs across all overlap sizes. This check does not use the separate assertion about the relative permutation that the log itself questions.

This is a numerical echo, not a binomial law for the three bins. Indeed independent fair directions would predict 25920 in the middle.
