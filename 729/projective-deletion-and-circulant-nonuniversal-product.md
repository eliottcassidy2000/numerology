# 729 — deletion count and circulant coefficient product

New exact occurrence: the ternary Hamming graph K3^8 has 6561 sites. To lower its functional layer count from 8 to 7 requires exactly 729 site deletions, realized as the kernel of a rank-two ternary syndrome map with each projective direction repeated twice. [Proof](https://github.com/eliottcassidy2000/each-problem/commit/5540e5764623d78685b804634d0ecfef5f976670).

Independent archived occurrence: in the p=13 circulant tournament run with S={1,3,7,8,9,11}, the nonuniversal coefficient product e_m (prod Q) is 729, chi_per=-17, and chi_per*e_m=-12393. [Pinned output](https://github.com/eliottcassidy2000/math/blob/432d099e1552c30a3e8dce49322af12d859e707b/05-knowledge/results/H_chi_bridge.out) under the p=13 section. The source expressly says H was too expensive there: 729 is not its Hamilton count.

Both are 3^6, but the first counts a kernel of actual sites and the second is a product in a circulant coefficient computation. Test whether the latter has a genuine six-coordinate ternary parametrization before proposing any stronger connection.