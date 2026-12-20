# 13,909: raw omissions and tournament cycle covers

**Current occurrence.** [Erdős's Gilbreath certificate](https://github.com/eliottcassidy2000/math/blob/c934d3fa5875e20ffa3a9172137d5ef51dd90f8c/research/erdos-gilbreath-row110-early-coalescence-13909-coarse-gaps.md) has 2^13909 independent coarse-band completions, because 13,909 selected half-gaps have two possible heights.

**Unrelated archive occurrence.** The [representation/permanent audit](https://github.com/eliottcassidy2000/math/blob/7b66a025891f3578697ec8b945f6d986c6ac50f0/05-knowledge/results/representation_permanent.out) displays −13,909 for the interval tournament on 11 vertices. Independently, its ordinary 0/1 adjacency permanent is **+13,909**: on ℤ/11 let i→j iff j−i is one of 1,…,5, and accumulate `dp[S∪{j}] += dp[S] A[|S|,j]` from `dp[∅]=1`, over unused j. This gives 13,909 cycle covers, not the Hamilton-path count and not a negative cardinality. The archived signed output is not used to certify the sign.

**Numerical coincidence:** number of uncertain prime-gap inputs versus number of cycle covers.
