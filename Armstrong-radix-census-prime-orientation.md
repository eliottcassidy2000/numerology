# Armstrong census: count, numeral, and value

[Dik Winter’s catalog](https://deimel.org/rec_math/dik2.htm) is indexed by radix. The [positive census audit](https://github.com/eliottcassidy2000/math/blob/dd25a3fd7541fb6d366c0f679348223948fc47e6/research/narcissistic-count-census-and-marked-twin-offset.md) and [OEIS A161952](https://oeis.org/A161952) give 202 in base 15; 203 counts zero as well. Those two conventions are displayed separately.

| Catalog radix | Count | Factorization | Proper-divisor sum | If the count is taken as a value, its two-digit Armstrong radix |
|---:|---:|---|---:|---|
| 2 | 1 | unit | 0 | none |
| 3 | 5 | prime | 1 | 3: digits (1,2) |
| 4 | 11 | prime | 1 | none |
| 5 | 17 | prime | 1 | 13: digits (1,4) |
| 6 | 30 | 2·3·5 | 42 | none |
| 7 | 59 | prime | 1 | none |
| 8 | 62 | 2·31 | 34 | none |
| 9 | 58 | 2·29 | 32 | 17: digits (3,7) |
| 10 | 88 | 2³·11 | 92 | none |
| 11 | 134 | 2·67 | 70 | none |
| 12 | 87 | 3·29 | 33 | none |
| 13 | 201 | 3·67 | 71 | none |
| 14 | 103 | prime | 1 | none |
| 15 | 202 | 2·101 | 104 | none |
| 15 (including zero) | 203 | 7·29 | 37 | none |
| 16 | 293 | prime | 1 | 138: digits (2,17) |

* An exact divisor link: 30 goes to 42 by proper-divisor summation, the operation used in the [20–41–42 clock](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/05-knowledge/results/aliquot_20_41_42_equivariant_comparison_and_rank_budget_20261209.md). The two ratios 58:87 and 134:201 are both 2:3, with cofactors 29 and 67. No dynamical equivalence follows.
* 88 occurs independently as the number of self-converse seven-vertex tournaments in the [radix/carry atlas](https://github.com/eliottcassidy2000/math/blob/553dd1014cab558bf86b8a072a21570b11cf13b1/05-knowledge/results/radix_carry_moments_and_tournament_orbit_dictionary_20261205/README.md). This is a same-number match, not a bijection. As an actual value, 134=(251)₇ is a three-digit Armstrong number; its count occurs in base 11, not base 7.
* The two norm coordinates of 293 give both the digits (2,17) in base 138 and the primitive triangle (68,285,293) in the [13–293 Pell splice](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/05-knowledge/results/prime_pair_13_293_even_leg_triangle_20261204/README.md). They use the same ordered square data, but the two conclusions use different formulas.
* 202=9²+11² has the right norm but not the marked divisibility in either orientation. The [all-radix value-ordered sieve](https://github.com/eliottcassidy2000/math/blob/d2326984fdc560650108b8493db43d8254f682a2/research/narcissistic-value-ordered-two-digit-sieve.md) proves why the mark matters: for a prime n=a²+c², one needs c≡1 mod a and c>a, so the orientation and radix are forced. This is not an argument about generic twin primes.
