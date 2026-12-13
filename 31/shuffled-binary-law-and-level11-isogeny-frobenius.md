# 31: shuffle normalizer and a Frobenius characteristic

* For equal shuffles of drivers 6,15,10, the [joint-shelf law](https://github.com/eliottcassidy2000/math/commit/e983dc9d1a7249c26570dcbc9281c893ad462c8d) gives limiting binary-shelf chance 3/31: the expected driver is (6+15+10)/3=31/3, and there are no zero drivers. [Slack result](https://app.slack.com/archives/C0CR5PHT4LR/p1797204804896559).
* Independently, over characteristic 31, the [level-11 5-isogeny signed-cycle replay](https://github.com/eliottcassidy2000/math/blob/0a5aa04bc85d3edb5d957d6e9512f635f5b1cd81/05-knowledge/results/weil_level11_isogeny_signed_cycle_fibres_20261211.md) uses Frobenius matrices with determinant 31 and trace 7. In particular `det([[1,-25],[1,6]])=31`; the matching matrix for the other lattice has the same determinant, but the signed 5-torsion cycle fibers differ.

The first 31 is the sum of three driver heights; the second is a residue characteristic and determinant. No equivalence is asserted.
