# 1312: a wall class count and a frozen-block threshold

[The hereditary extension census](https://github.com/eliottcassidy2000/each-problem/commit/b1f2ca343ef8f8845eb72dda9c717d0d812e3169) counts 1312 distinct **unmarked** half-turn tournaments at order nine with a freely chosen total order on ties. It reports 11,924 extensions passing the deletion filter before deduplication, not 1312 labelled tests. Its recognition criterion is [here](https://github.com/eliottcassidy2000/each-problem/commit/ca75076e7712b9aaaf602b5de0a4bba0e6370605).

An independent use in [Codex S61, single coherent block](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L52921-L52962) is the conservative starting shift for a diagonal-freeze estimate at k=10. There m=9, error bounded by 7·binom(9,2)/M = 252/M, and the available margin is 102803/535080. The quotient 252·535080/102803 lies strictly between 1311 and 1312, so 1312 is the first integer shift where this specific upper bound pays for the margin.

One counts quotient classes, the other is a sufficient shift, not an observed transition. Numerical echo only.
