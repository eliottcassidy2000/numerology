# 4301: a recurrent state and a truncated alternating sum

In the [PRIMEGAME predecessor calculation](https://github.com/eliottcassidy2000/each-problem/commit/b6e96beed5fd701307ec656c73349a2d04f867da), 4301 is one of the six bases in the second family. Applying the **first** enabled fraction in the displayed list gives the exact orbit

    4301 → 17765 → 16302 → 9867 → 8671 → 23023 → 4301.

The instruction indices, numbered from one, are 7, 2, 4, 5, 6, 1. The six distinct integers certify period six.

The [archived Paley calculation](https://github.com/eliottcassidy2000/math/blob/6f45613c38976837b0177edb457e7579e2e0d583/05-knowledge/results/paley_betti.out#L59-L63) prints 4301 for order 11. Its displayed values through degree six give 1−5+4305=4301. This is the alternating sum of that **truncated output**, not evidence that the full homology has that Euler characteristic.

Numerical echo only: the first occurrence names a state of a deterministic map. The second subtracts ranks. Neither yields the other.
