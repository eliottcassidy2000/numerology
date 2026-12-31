# 11539: erased-site conflicts versus a five-speed numerator

The [8,192 half-gap erasure compiler](https://github.com/eliottcassidy2000/each-problem/commit/5e49409de7b2635a126d760027488f1e3cde22cd) reports 11539 conflict edges among 3738 eligible sites under its sparse-support rule. This is the number of incompatible pairs, not the number of selected sites or the optimum saving.

In the [earlier runner margin table](https://github.com/eliottcassidy2000/math/blob/6f45613c38976837b0177edb457e7579e2e0d583/05-knowledge/results/lrc_runner_margin_kps.out#L30-L32), the five speeds {1,5,7,8,9} give a cap of 11539/22680 at n=18, k=12. To verify that fraction, cut [0,1] at all interior (18j±1)/(18v) for those speeds v. Sum each subinterval length when its midpoint t has distance from vt to the nearest integer greater than 1/18 at every speed. The exact sum reduces to the displayed fraction.

Numerical echo only: one integer counts edges, the other is the reduced numerator of a length.
