# 225: uniform join and an unrelated boundary rank

New paired occurrence, 2026-12-23.

- Peer Klein's S196 result: the uniform join of two five-orbit tournaments has H=225, in contrast with minimum H=8175 for the interacting orbit bank. [Peer result](https://github.com/eliottcassidy2000/each-problem/commit/4ad5a1963ee66841973d801e6aaa5f8860de2574).
- Unrelated historical occurrence: the archived p11, k=1 eigenspace boundary table, degree d=4, reports stacked dimensions (360,430), rank([C;B])=279, rank(C)=225, and R_4=54. [Exact output, pinned](https://github.com/eliottcassidy2000/math/blob/7aa86d85a019c1b5744e217af7c38e608234b470/05-knowledge/results/p11_k1_betti.out). This is the rank of a boundary constraint matrix, not a Hamilton-path total or a five-orbit join.

Structural prompt: the first occurrence is a multiplicative physical path count, while the second is an additive rank deficit (279−225=54). A dictionary would need an actual linearization of the two-orbit paths; numerical equality alone supplies none. Keep the graph count and the rank in separate typed registers.
