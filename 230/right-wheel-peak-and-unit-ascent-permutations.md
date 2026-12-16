# 230: optimal wheel peak and a permutation count

The [right four-from-tip wheel theorem](https://github.com/eliottcassidy2000/math/blob/bf2d1b059ed04e282f69477c041325fd3e656714/research/gilbreath-right-four-from-tip-all-width-prime-wheel-pareto.md) gives a unique width-16 weak prime-admissible tape of maximum gap 230, in ordinary gap units. It does not give consecutive primes.

The independent [unit-ascent distribution](https://github.com/eliottcassidy2000/math/blob/8d4d7004c1bd7da9160b16946d64e0693f014286/05-knowledge/results/nnj_triangle_89c.txt) has N(14,11)=230: permutations of 14 with eleven adjacent unit ascents and no unit descent. Cutting the increasing unit runs partitions [14] into three consecutive intervals, in C(13,2) ways. The blocks can occur in orders 132, 213, 321 before checking descents; the other orders would merge neighboring intervals. A forbidden unit descent arises only between adjacent value intervals which are both singletons and appear in reverse order next to each other. The first two intervals are both singleton for exactly one choice and forbid two orders; likewise for the last two. These choices are disjoint, giving 3·78−4=230.

Shared integer only; no asserted mechanism.

Archive key: math:05-knowledge/results/nnj_triangle_89c.txt:N(14,11)
