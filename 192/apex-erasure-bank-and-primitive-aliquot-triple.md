# 192 raw reads and the normalized aliquot sum at 1001

In [the 2,450-gap apex calculation](https://github.com/eliottcassidy2000/math/blob/298d52592cd7552329ce7ddd96f59f53092a1a3f/research/heraclitus-gilbreath-2450-half-gap-and-endpoint-mixed-budget.md), a fixed bank of 192 distinct endpoint/gap reads is necessary and sufficient for one announced erasure. There are 64 disjoint terminal pairs, and each needs its gap plus redundant endpoint coverage.

In the earlier [aliquot-orbit study](https://github.com/eliottcassidy2000/math/blob/1883e1f4033512bac4bd841adc4ad0215cfeba3f/05-knowledge/results/session82_decimal_aliquot_square_sum_20261028/ORBIT_CONNECTIONS.md), 1001→343 gives 1001+343=1344, whose primitive triple after dividing by gcd 7 is 143+49=192. The original edge is not square-sum: the test uses 7·192, not 192 alone.

This is an exact numerical echo between a read count and a normalized divisor sum, not a common construction.