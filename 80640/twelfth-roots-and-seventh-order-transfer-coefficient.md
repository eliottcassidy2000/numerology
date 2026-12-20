# 80,640: twelfth roots and a transfer moment coefficient

[Neményi's power-law counterexample](https://github.com/eliottcassidy2000/math/blob/647578d3a6db924c0c8f1dcfcd06bb30147ec504/research/nemenyi-moore-nested-power-root-test-bayes-boundary.md) has 80,640 twelfth roots of a fixed product of eight disjoint transpositions. There must be two four-transposition packets, each lifted to an 8-cycle. The count is `[8!/(2!(4!)²)] · [(4−1)!2³]² = 2·8!`.

The [older transfer trace calculation](https://github.com/eliottcassidy2000/math/blob/ba7b397c79e685b3197a665847a8e230b7ca9c37/04-computation/transfer_c_n7_general.py) instead records 80,640 as the coefficient of `bc` in the sixth moment `m6` at order seven, alongside a separate Hamiltonian-path term. This is a numerical echo between a root-fiber count and a polynomial coefficient, not a root interpretation of the transfer calculation.
