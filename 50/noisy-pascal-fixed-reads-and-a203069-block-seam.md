# 50: fixed Pascal audit reads and an A203069 separation gap

- [Sparse Pascal audit](https://github.com/eliottcassidy2000/math/commit/5b03e4718ec83f7536e500497a1b91e9e9cf2a13): at width 27 with at most two odd inputs the ten mandatory named rows need five copies each in a fixed audit tolerating one lie and two visible erasures: (2·1+2+1)·10=50 reads. The corresponding adaptive cost is 23.
- [A203069 connected prime-query expansion](https://github.com/eliottcassidy2000/math/blob/5febafc5a010240de6a3d4eb18ab433a97d77b70/05-knowledge/results/a203069-fifth-order-prime-query-and-48-cutoff.md): if the last blocker in one block and the first in the next differ by at least 50, the width-eight reset makes both reward statistics additive across the cut.

The first 50 is a worst-case probe budget; the second is arithmetic spacing in a greedy permutation's blocker model. No shared mechanism is asserted.
