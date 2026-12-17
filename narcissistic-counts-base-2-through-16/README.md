# Narcissistic numbers: 15 radix counts, not 15 decimal fixed points

Sources: [Dik Winter's computed Armstrong catalog](https://deimel.org/rec_math/dik2.htm), [the OEIS radix index](https://oeis.org/wiki/Perfect_Digital_Invariants), and [the prior radix-carry / tournament dictionary](https://github.com/eliottcassidy2000/math/blob/553dd1014cab558bf86b8a072a21570b11cf13b1/05-knowledge/results/radix_carry_moments_and_tournament_orbit_dictionary_20261205/README.md). Each positive count includes b−1 trivial one-digit values. Base 15 is the one place where the supplied list changes convention: 203 includes zero; the [positive OEIS catalog](https://oeis.org/A161952) has 202. We independently counted 202 distinct positive strings in Winter's base-15 section and checked their digit-power identities.

The last column lists *every* radix in which the displayed positive count itself is a **multidigit** Armstrong number. It is not a count of Armstrong numbers in that radix. The finite scan divides the given value by each integer base from 2 through the value; larger bases make it a trivial one-digit fixed point.

| Radix b | Supplied count → positives | Factorization of positives | b²+1 | Two-digit solutions (decimal) | ≥3-digit positives | Count itself in a nontrivial radix |
|--:|--:|:--|:--|:--|--:|:--|
|2|1|1|5|none|0|none|
|3|5|5|2·5|5, 8|1|12 (base 3)|
|4|11|11|17|none|8|none|
|5|17|17|2·13|13, 18|11|122 (base 3), 14 (base 13)|
|6|30|2·3·5|37|none|25|none|
|7|59|59|2·5²|10, 25, 32, 45|49|none|
|8|62|2·31|5·13|20, 52|53|332 (base 4)|
|9|58|2·29|2·41|41, 50|48|37 (base 17)|
|10|88|2³·11|101|none|79|none|
|11|134|2·67|2·61|61, 72|122|251 (base 7)|
|12|87|3·29|5·29|29, 125|74|none|
|13|201|3·67|2·5·17|17, 45, 85, 98, 136, 160|183|none|
|14|103|103|197|none|90|none|
|15|203 → 202|2·101|2·113|113, 128|186|none (202 or 203)|
|16|293|293|257|none|278|(2,17) (base 138)|

## Archive connections, ranked by what they actually preserve

1. **A literal shared mechanism: local root ownership.** For the two-digit subproblem, (2a−b)²+(2d−1)²=b²+1. This gives exactly tau(b²+1)−2 solutions. The marked polynomials at b and b+2 never share an odd prime divisor. The [companion proof](https://github.com/eliottcassidy2000/math/blob/af17de8bed1b79c5839e9df30b601e4daf4817c6/research/hardy-narcissistic-two-digit-root-sieve-twin-dictionary.md) also proves cumulative averages B log B/π on even bases and 2B log B/π on odd bases. Once a residue is marked, its unsigned contribution is counted with an endpoint error. The [twin quotient-energy note](https://github.com/eliottcassidy2000/math/blob/7d99825ad774fed886b1a72c696158c46971b2a7/research/hardy-twin-chowla-fixed-cut-four-mobius-dispersion.md) keeps analogous marks but has a signed Möbius payload. That is exactly where the analogy stops and where the open cancellation sits.
2. **A small exact wheel join.** 30 is the 2·3·5 wheel. Its twin-start residue classes are precisely 11, 17 and 29. Two are supplied counts; 29 divides 58, 87 and the supplied zero-inclusive 203. This is an exact residue computation and a coincidence between the two lists, not a production law. The decimal base with 88 positives has no two-digit solutions because 10²+1=101 is prime. The [actual prime quartet around 100](https://github.com/eliottcassidy2000/math/blob/3b7621ec53bea239bdd6af7f413f893edf127125/research/weil-gilbreath-short-alternating-gap-exact-span-table.md) has twins (101,103) and (107,109), with 103 independently the base-14 positive count. The 11 and 17 also mark [different fault budgets](https://github.com/eliottcassidy2000/abstract-structures/blob/25beee2bd7192c4f4ef7923f9ebe991102349871/research/gilbreath-four-mask-modulus-first-three-four-read-threshold.md) in the prepared-mask model.
3. **One number, several kinds of fixed points.** The archive computes 88 self-converse tournaments at order 7 by twisted Burnside; decimal has 88 positive digit-power fixed points by a radix-dependent histogram test. Relabeling and digit histograms both quotient a large search, but their fibers and fixed conditions differ. Contrast the actual digit equalities 62=3³+3³+2³ in base 4 and 134=2³+5³+1³ in base 7. For the supplied count 203 there is a notation trap: the genuine base-4 Armstrong *string* 203 has decimal value 35, not 203. At the other end, 293 really is 2²+17²=2·138+17 in base 138.
4. **Named archive echoes, not transfers.** 1 is the normalized target and the sole positive base-2 fixed point. 5 is the base-3 count and also the fixed point 12 in that base. 59 is [the first shortcut descent time of Collatz seed 27](https://github.com/eliottcassidy2000/math/blob/2a4b11b61dba05c06cafcca571c9f536b30a6555/05-knowledge/results/session53_g27_collatz_cooper_20261024/collatz27-repeated-block/REPORT.md), not a digit cutoff. 62 is [the verified tournament order in A000568(62)](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/04-computation/a000568_n62_verified.txt); 58 is [a marked Moore-57 incidence coefficient](https://github.com/eliottcassidy2000/math/blob/ab0beae0cfe5cf7af44d4ad93055df856a02cbe1/05-knowledge/results/moore57_mod5_laplacian_empty_59_shell_20261210.md); 87 is [a statistic on regular seven-vertex tournaments](https://github.com/eliottcassidy2000/math/blob/2f848ee2a42f3ffd1964e0f6d47fa806a2cb6011/01-canon/theorems/THM-257-bibd-uniformity-n7.md). The larger counts have two clean multiplicative coincidences: 134=2·67 and 201=3·67; the decimal literal 203=3·67+2=7·29 also occurs as [a tournament Hamilton-path count](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/session194/weak-parent-certificate/PROOF.md). 293 is [a marked ledger size in the spectral archive](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/00-navigation/S75.md). None of these coincidences enters the Gaussian divisor proof or settles Hardy–Littlewood.
