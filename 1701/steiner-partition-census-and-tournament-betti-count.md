# 1701 = S(8,4) = 7·3^5

Hadamard's [repeated orientation support Smith residue law](https://github.com/eliottcassidy2000/math/commit/c1e1a9f359ea465f3bf4cff8a79e369b63344d0d) checks 1,701 color partitions at (m,d)=(8,4), the Stirling number S(8,4). Confirmed by S(n,k)=kS(n-1,k)+S(n-1,k-1). The exact partition count is distinct from the optimal support count 14q for q≥2.

Two unrelated archived appearances:
* [Tournament Betti sample](https://github.com/eliottcassidy2000/math/blob/4dd7fe3fc62d08844cefa1560ab1ba9e75812720/05-knowledge/results/beta_higher_check.out): 1,701 of 2,000 sampled six-vertex tournaments have Betti vector (1,0,0,0,0,0), while 272 have beta1=1 and 27 beta3=1.
* [Eight-vertex Hamilton path moat sample](https://github.com/eliottcassidy2000/math/blob/4dd7fe3fc62d08844cefa1560ab1ba9e75812720/05-knowledge/results/moat_n8_analysis.out): 1701=7·3^5 occurs as the next term of the historic sevenfold sequence; explicitly beyond maximum 661 in that sample, so it was NOT tested there. No global prohibition or Chan–Pak obstruction is implied.

The factorization is exact, but the two numerical echoes (sampling count and untested target) have no established equivalence to the Stirling count. Retaining that distinction protects the structural dictionary from false coverage claims.
