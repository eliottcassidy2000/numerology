# First 25: two Farey norm metrics, curvature and digital invariant atlas

[Proof and exact replay](https://github.com/eliottcassidy2000/math/blob/d6c1bdcba1bf2716108e4cda3eb0f6a0de80144f/research/fermat-first-25-farey-gauss-eisenstein-norm-divisor-ghost-triangles.md). Extends [first 42](../surveys/first-42-fermat-cross-index-and-proof-forks.md) with a different mathematical carrier. For each k, the first norm polynomial counts Gaussian factor-pair orbits, the second Eisenstein. Nonaxis G counts two-digit narcissistic numbers bijectively (base 1 only formal). D_G,D_E restrict both factor norms <=25. Node G/E tells whether k itself occurs as a primitive squared norm.

| k | k²+1 | nonaxis G | D_G | k²+k+1 | D_E | node |
|---:|---|---:|---:|---|---:|---|
| 1 | 2 | 0 | 2 | 3 | 2 | GE |
| 2 | 5 | 0 | 2 | 7 | 2 | G |
| 3 | 2·5 | 2 | 4 | 13 | 2 | E |
| 4 | 17 | 0 | 2 | 3·7 | 4 |  |
| 5 | 2·13 | 2 | 2 | 31 | 0 | G |
| 6 | 37 | 0 | 0 | 43 | 0 |  |
| 7 | 2·5^2 | 4 | 4 | 3·19 | 2 | E |
| 8 | 5·13 | 2 | 2 | 73 | 0 |  |
| 9 | 2·41 | 2 | 0 | 7·13 | 2 |  |
| 10 | 101 | 0 | 0 | 3·37 | 0 | G |
| 11 | 2·61 | 2 | 0 | 7·19 | 2 |  |
| 12 | 5·29 | 2 | 0 | 157 | 0 |  |
| 13 | 2·5·17 | 6 | 2 | 3·61 | 0 | GE |
| 14 | 197 | 0 | 0 | 211 | 0 |  |
| 15 | 2·113 | 2 | 0 | 241 | 0 |  |
| 16 | 257 | 0 | 0 | 3·7·13 | 2 |  |
| 17 | 2·5·29 | 6 | 0 | 307 | 0 | G |
| 18 | 5^2·13 | 4 | 2 | 7^3 | 0 |  |
| 19 | 2·181 | 2 | 0 | 3·127 | 0 | E |
| 20 | 401 | 0 | 0 | 421 | 0 |  |
| 21 | 2·13·17 | 6 | 0 | 463 | 0 | E |
| 22 | 5·97 | 2 | 0 | 3·13^2 | 0 |  |
| 23 | 2·5·53 | 6 | 0 | 7·79 | 0 |  |
| 24 | 577 | 0 | 0 | 601 | 0 |  |
| 25 | 2·313 | 2 | 0 | 3·7·31 | 0 | G |

At cutoff25 the Gaussian sector heptagon has (7 vertices,11 edges,5 faces), full circle (24,45,22). Eisenstein sector has (6,9,4), full (30,57,28). The common edge-count identity E_count=2V−3 gives exact restricted divisor-sum identities at all N and transports the primitive circle lattice error. First quotient ghosts {1,5,65} and {1,3,91}; both appear when one hidden norm ray is forgotten. Exact marked triangle gluing failure despite every pairwise norm edge feasible. See proof for quadratic Vieta condition and digit bijection; no numerical count alone identifies a Moore graph, tournament, or absolute shtuka.