# 1742: a guard cost and an overlap numerator

The [two-resource guard table](https://github.com/eliottcassidy2000/each-problem/commit/165197d38d76960d17dbc259b6044be583b3acaf) prices the successful ten-prime bank at 2²¹ half-gaps by the sum 11+17+23+31+47+97+131+157+401+827=1742. The cheaper-by-count nine-prime bank has a larger sum.

The [older runner overlap calculation](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L23593-L23595) gives the third overlap sum for eight consecutive sites as 1742/5145. This can be checked directly: for each span d=2,…,7 choose one of 8−d left endpoints, then interior offset i=1,…,d−1. Sum (8−d) gcd(i,d)/(49d) over d and i.

Only the number coincides. A cost in the first calculation is a reduced numerator after summing rational masses in the second.
