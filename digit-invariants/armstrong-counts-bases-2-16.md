# The fifteen Armstrong census totals: aliquot, totient and decimal cube atlas

These are the positive Armstrong counts for bases 2 through 16, with the base-15 term corrected to 202 following [Winter/Myers](https://oeis.org/A161952). The supplied 203 is the corresponding count if zero is included there. The [mathematical table](https://github.com/eliottcassidy2000/math/blob/02ffd19c63e56ab3d696bd538984723cb65483e1/research/narcissistic-base-counts-gaussian-fibers-and-prime-readout.md) separately records factorizations, changes from base to base, the two-digit and longer layers, and which totals are themselves nontrivial Armstrong numbers. The [Winter enumeration](https://deimel.org/rec_math/dik2.htm) is the catalog reference. Here the **integers that happen to be the totals** are fed into different arithmetic maps; this is not iteration of the original base-indexed census.

| Census base | Total N | Aliquot s(N) | φ(N) | Decimal digit-cube attractor | Preperiod |
|---:|---:|---:|---:|---|---:|
| 2 | 1 | 0 | 1 | 1 | 0 |
| 3 | 5 | 1 | 4 | 371 | 6 |
| 4 | 11 | 1 | 10 | 371 | 8 |
| 5 | 17 | 1 | 16 | 371 | 8 |
| 6 | 30 | 42 | 8 | 153 | 3 |
| 7 | 59 | 1 | 58 | 371 | 10 |
| 8 | 62 | 34 | 30 | 371 | 8 |
| 9 | 58 | 32 | 28 | 370 | 8 |
| 10 | 88 | 92 | 40 | 370 | 3 |
| 11 | 134 | 70 | 66 | 371 | 4 |
| 12 | 87 | 33 | 56 | 153 | 8 |
| 13 | 201 | 71 | 132 | 153 | 5 |
| 14 | 103 | 1 | 102 | 133 → 55 → 250 → 133 | 3 |
| 15 | 202 | 104 | 100 | 217 → 352 → 160 → 217 | 2 |
| 16 | 293 | 1 | 292 | 371 | 8 |

## Exact threads worth keeping

- **30→42**, while φ(62)=30. The first is the aliquot identity σ(30)=72. It lies near the archive’s [20,41,42 comparison](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/05-knowledge/results/aliquot_20_41_42_equivariant_comparison_and_rank_budget_20261209.md), but σ(20)=42 is a different mechanism and the rank or period there is not the base-six count.
- **59→58 by the totient**, but 59 is the base-seven count and 58 is the base-nine count. The intervening 62 is the base-eight count, not a missed arithmetic iterate.
- **(58,87) and (134,201)** are paired by the exact compressed formula s(2p)=p+3, s(3p)=p+4, with p=29 and p=67. Their outputs are respectively (32,33) and (70,71). This is a genuine common factor-type link, not an explanation of why those bases have those totals. The previous [square-sigma atlas](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/05-knowledge/results/session82_decimal_aliquot_square_sum_20261028/SQUARE_SIGMA_EDGES.md) uses a separate multiplicative signature filter.
- **88=2³·11** has σ=180 and s=92; it is the positive decimal Armstrong population, not itself a decimal Armstrong number. Its digital cube orbit ends at 370 after three steps. Removing the digit-length index would confuse the census with the different fixed-cube map.
- **103** is the only one of these fifteen inputs entering a nontrivial cycle under decimal digit cubing: 103→28→520→133→55→250→133. This recovers, on a named census input, the cycle in the [digit-cube ternary gate atlas](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/05-knowledge/results/digit_cube_ternary_gates_two_step_20261208/README.md). The supplied **203** has s=37, φ=168 and enters 371 after seven decimal-cube steps. The corrected **202=2·101** has s=104, φ=100 and enters the 217→352→160 cycle in two steps. Neither 202 nor 203 is a multidigit Armstrong integer in any base, although the *spelling* 203 in base four represents 35, which equals 2³+0³+3³.
- **293** is the base-sixteen count and also the two-digit Armstrong integer with digits (2,17) in base 138. It is prime; s(293)=1 and φ(293)=292. The two-digit representation obeys the same Gaussian-circle rule as the base 2..16 two-digit sector, independent of its role as a count.
- **1,5,11,17,59,103,293** have aliquot outputs zero at the unit and one at the six primes. This is a primality property of the count values, not a relationship to density of prime starts in a fixed digit stratum.
- The decimal cube outputs in the table all preserve N mod 3, because d³≡d and 10≡1 mod 3. Thus the [mod-three ternary clock](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/05-knowledge/results/parity_dual_cube_digits_singer_13_26_20261204/README.md) is an actual invariant here. It does not identify the attractor: 103 and 58 are both 1 mod 3 but enter the 133–55–250 cycle and 370, respectively; matching the residue is only a necessary filter.

The finite table can be reproduced by trial division and repeatedly applying x↦Σ decimal_digit(x)³ until the first previously encountered x. The count of base-b narcissistic numbers varies the exponent with digit length and the radix; the iterated decimal cube uses *one fixed radix and exponent*. That distinction is the point of keeping both registries. No numerical coincidence proves the Hardy–Littlewood triangle deficit.
