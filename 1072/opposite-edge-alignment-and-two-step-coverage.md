# 1072: opposite-edge alignment and two-step coverage

* [Cube-root packet imbalance](https://github.com/eliottcassidy2000/each-problem/commit/893e69b1c31656709a24094b2f103a200ca07f62): on 3003 six-mark cores with fast triple (15,16,17), the permutation-invariant opposite-edge norm is strictly larger than **both** unaligned norms in 1072 rows. Another 898 lie below both and 1033 are intermediate or tied. This is not the number whose norm changes under reversal.
* [S20fq, Hamming coverage](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/05-knowledge/results/waggly_coverage_s20fq.out): at m=10 the first distance contributes 290 edges; the second adds 782, so the **cumulative** coverage is 1072 out of 1540. The next layer raises that to 1484.

Numerical echo only: one count uses a strict comparison among three observations on the same input, the other a union across distances. Neither the denominators nor the counted objects agree.
