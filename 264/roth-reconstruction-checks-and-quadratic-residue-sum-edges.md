# 264: reconstruction checks and a quadratic-residue graph

- **Roth graph replay:** the [mixed-tail two-cap experiment](https://github.com/eliottcassidy2000/math/blob/a68ae81a284336b9c9e130d1ad9eb3ad70162db1/research/roth_mixed_tail_exact_two_cap_graph_reconstruction.md#L38) compared named branch reconstruction with full coefficient elimination on 264 input cases.
- **Unrelated earlier graph count:** the [quadratic-residue-sum census](https://github.com/eliottcassidy2000/math/blob/d48aaa3244d23e95a0d5bb631a3223c456d4637f/05-knowledge/results/qr_sum_graph.out#L135-L148) has 33 nonzero square vertices modulo 67. Both the square-sum and nonsquare-sum graphs have 264 edges, each with degree 16 at every vertex. Multiplication by a square acts transitively on vertices, so the count follows already by counting the 16 square neighbors of 1; no sum is zero because −1 is a nonsquare. Direct enumeration of the 528 unordered pairs confirms the split.

This is a numerical echo: one count is the number of test inputs and the other is a graph edge count. The regularity explanation does not transfer to the two-cap theorem.
