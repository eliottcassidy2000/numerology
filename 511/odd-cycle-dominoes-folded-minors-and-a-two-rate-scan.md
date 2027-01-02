# 511: odd-cycle dimers, folded minors, and an independent interval of tests

In the [two-rate runner replay](https://github.com/eliottcassidy2000/each-problem/commit/4b95a156a966be0239cd29c0461a1f6352baa28f) there are 511 translated quadruples: one for each T from 2 through 512, inclusive. This is a chosen range, not a period or a rigidity theorem.

The older [cyclic independence calculation](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/05-knowledge/results/independence_closed_form_23.out#L1-L12) has 511 as an intrinsic weighted count, I(C₉,2). There is a literal bijection with the nonempty square-minor positions of the [nine-gap folded triangle](https://github.com/eliottcassidy2000/math/commit/52d96ef86d7a2c0f6c0e51dfc32d7594ae88eae7).

* On a labelled odd cycle of length n, each chosen vertex starts a forward domino with one of two colors. Independence is exactly nonoverlap. Encode monomers by 0, dominoes by 10 or 11. Every zero forces a boundary just after itself, so every cyclic bit string with a zero decodes uniquely: pair consecutive ones after the preceding zero, with a leftover one taking the next zero. The all-ones string cannot tile an odd length. Its loss is essential.
* Complement the bits, then append a parity bit. These are exactly the nonempty even subsets of positions 0 through n. For size 2k take the smallest k positions as row indices and reflect the largest k by j ↦ n−j for column indices. The two halves are strictly separated, precisely the condition max row + max column < n. The map is reversible.

Thus 511 is intrinsic to both combinatorial counts. The matching runner scan length is just a numerical echo.