# 945 — cubic magic center systems and square-sum port matchings

The 2r-port [square-sum connected-union response](https://github.com/eliottcassidy2000/each-problem/commit/0bcd27cec49355f7c136d91f4c83158ef1aed4b9) has 945 physical matchings at r=5, with 35 explicit negative directions.

A distinct historical occurrence is [S143's complete real cubic magic classification](https://github.com/eliottcassidy2000/math/blob/40d2e8256754b1bde20a239595e6264bea5cc1f0/05-knowledge/results/session143_magic_square_cyclic_bridges_20261103/magic_cycle/THEOREM.md#03-full-real-cubic-classification). It checks 945 five-by-three real kernel systems: choose one of nine input indices as center, then pair the remaining eight into four opposites (105 possibilities). There are 914 rank-three, 30 rank-two, one rank-one system. Additional magic constraints eliminate the nonodd rays.

The count has an exact bijection: adjoin a dummy tenth label, pair it with the marked center, and retain the four opposite pairs. This gives every perfect matching of ten labels once. The *matrix meanings* are entirely different (magic polynomial linear constraints vs connected union of port matchings); there is no asserted equality of ranks, spectra or proofs. In particular the 945 echo is more than a coincidental integer but less than a transfer of the spectral result.
