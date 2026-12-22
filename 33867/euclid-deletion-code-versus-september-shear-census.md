# 33,867 — two different measurements on the same labelled cube ensemble

Euclid's alternating-rank deletion-code audit exhausted 33,867 simple graphs of sizes one through six: [proof](https://github.com/eliottcassidy2000/math/blob/7c804c01eec65b28d0d5a1dc57103090d439b847/research/euclid-alternating-rank-robust-deletion-code-logarithmic-nullity-transition.md).

A historical independent occurrence is the September 8 [tournament shear cycle audit](https://github.com/eliottcassidy2000/math/blob/41b88bd18ee1ad4db5c8064b93a425d3496a7f3e/05-knowledge/results/tournament_shear_cycles_20260908.out), which evaluates signed flow, strong connectivity, weighted substitutions, and boundary taxes for 33,867 unit tournaments. For n=6 alone its strong-negative, strong-positive and strong-zero bins contain 2,880, 16,080 and 3,360 instances.

Exact shared enumeration: sum_{n=1}^6 2^{binom(n,2)} = 1+2+8+64+1024+32768 = 33867. Fix vertex order and encode an arc by the corresponding upper-triangular bit, giving a bijection to the simple-graph adjacency bank. Deletion-code viability and tournament shear sign are separate statistics, not established equivalent. The common ensemble permits a joint cross-tab without changing sampling weights; quotienting by permutation before cross-tab would lose the fixed-order chart. This is a structural enumeration connection, not an implication about a conjecture.
