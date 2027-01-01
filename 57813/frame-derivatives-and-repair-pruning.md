# 57813: derivative comparisons versus pruned search nodes

In the [hollow-frame moment replay](https://github.com/eliottcassidy2000/each-problem/commit/c3d3915409a77e0ebb9021a2e00a055ed2a3edd1), the integer 57813 counts derivative comparisons, with 4,165 full histogram comparisons counted separately.

In the earlier [archive output](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/04-computation/erdos_pg23_repair_exact.out#L130), profile 129 reports **57,813 pruned nodes** in a search of 1,975,317 nodes over 11 orbits. These are branches skipped rather than equalities tested.

Numerical echo only. No identity between the two computations is implied.
