# 9438: number of bases versus search height

The [single-far weighted runner comparison](https://github.com/eliottcassidy2000/each-problem/commit/edcec9f0ca6cf33d112c6df071f373a1471358b8) fixes zero in a base drawn from 0 through 14, of size k−1 for k=8,9,10. The number of bases is binom(14,6)+binom(14,7)+binom(14,8)=3003+3432+3003=9438.

In the earlier [coupled Gilbreath wheel experiment](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/research/gilbreath-one-mark-wheel-coupled-start-sharp-heights.md), 9438 is the scaled height through which the concatenated-block search runs. The number of unordered prefiltered mark/offset candidates there is 730, not 9438; the shared-start search has a different cutoff.

Numerical echo only: the size of a family is not the maximum value of a parameter indexing a different search.
