# 32,764: binary-tail replay versus square-sum orientations

- [Hardy's neutral-append parity observer](https://github.com/eliottcassidy2000/math/blob/10da10d2303409391877bb63f72dd20f28d970bc/research/hardy-gilbreath-binary-tail-weight-parity-observability.md) was checked on all binary tails of widths 2 through 14. Their count is 2²+…+2¹⁴=32,764.
- In the [November square-sum orientation census](https://github.com/eliottcassidy2000/math/blob/8ba8f4178e9c126fa9d2eb82d22a4cdd6cc71704/05-knowledge/results/session148_square_sum_20261103/oriented/orientation.normal.out#L1-L2), the 15-vertex square-sum graph has 15 edges; exactly four of its 32,768 orientations contain a directed Hamiltonian path, leaving 32,764 with none.

Both counts are 2¹⁵−4, but the exclusions differ: the first removes widths zero and one from a geometric series (equivalently subtracts four from the next power of two), and the second excludes four concrete orientations. No correspondence of tails and orientations is asserted.
