# Narcissistic base counts 2–16: numerical and structural cross-index

[Full proof, integer replay, and twin/Fermat bridge](https://github.com/eliottcassidy2000/math/blob/f6e5341899c57137c9e6c45298f509c72ce9a48c/research/fermat-narcissistic-circle-split-shell-twin-deficit.md).

## 1. Audit and numerological index

The sequence is **A068072**, the counts of positive narcissistic (pluperfect digital invariant) integers in bases 2 through 16. A k-digit base-b integer is narcissistic if n=∑d_i^k. Its count includes b−1 trivial one-digit positives. [Dik Winter's original base-by-base catalog](https://www.deimel.org/rec_math/dik2.htm) and [OEIS's base-15 positive catalog](https://oeis.org/A161952) give 202 in base 15. Your 203 is exactly that catalog **with zero included**, unlike the surrounding positive counts. The final 293 is correct ([base 16](https://oeis.org/A161953)). Counts in bases 2–6 were independently checked in the archive; the larger counts and largest occupied widths come from Winter's catalog and [A299040](https://oeis.org/A299040), not a claim of re-enumerating all its huge histogram spaces.

The elementary candidate length cutoff K_b is the last k with k(b−1)^k≥b^(k−1). The ratio of successive sides after division is (1+1/k)(b−1)/b, decreasing and below one once k>b−1, so the first failure is permanent. A count is **not** the number of all admissible histograms: each requires exact digit replay.

| Base b | Positive count A | A−(b−1) | Two-digit count | Three+ digits | Last actual width | Size cutoff K_b | b²+1 factored |
|---:|---:|---:|---:|---:|---:|---:|---|
|2|1|0|0|0|1|2|5|
|3|5|3|2|1|3|7|2·5|
|4|11|8|0|8|4|13|17|
|5|17|13|2|11|14|20|2·13|
|6|30|25|0|25|18|28|37|
|7|59|53|4|49|23|35|2·5^2|
|8|62|55|2|53|29|43|5·13|
|9|58|50|2|48|30|52|2·41|
|10|88|79|0|79|39|60|101|
|11|134|124|2|122|45|69|2·61|
|12|87|76|2|74|51|78|5·29|
|13|201|189|6|183|61|87|2·5·17|
|14|103|90|0|90|64|97|197|
|15|202|188|2|186|67|106|2·113|
|16|293|278|0|278|73|116|257|

All two-digit counts independently computed by the exact equation below. A useful secondary census treats the **count itself** as an integer, not as a base label. For each count A, I checked all bases 2≤c≤A in which A is a *multidigit* narcissistic number; bases larger than A are trivially single-digit. Rule 90 support is for the single-cell seed at row A, exactly 2^popcount(A) by Lucas.

| A | Factorization | φ(A) | σ(A) | Rule 90 support | Multidigit fixed point in other bases (digits written as decimal labels; a,b,... mean 10,11,...) |
|---:|---|---:|---:|---:|---|
|1|1|1|1|2|—|
|5|5|4|6|4|3:(1,2)|
|11|11|10|12|8|—|
|17|17|16|18|4|3:(1,2,2); 13:(1,4)|
|30|2·3·5|8|72|16|—|
|59|59|58|60|32|—|
|62|2·31|30|96|32|4:(3,3,2)|
|58|2·29|28|90|16|17:(3,7)|
|88|2^3·11|40|180|8|—|
|134|2·67|66|204|8|7:(2,5,1)|
|87|3·29|56|120|32|—|
|201|3·67|132|272|16|—|
|103|103|102|104|32|—|
|202|2·101|100|306|16|—|
|293|293|292|294|16|138:(2,17)|
|203 (mixed convention)|7·29|168|240|32|—|

**Independent versus structural coincidences.** The table's factorization and other-base checks are exact. These cross-connections distinguish where a mechanism actually transfers.

- 1: unique positive binary invariant, singleton tournament, multiplicative identity. Those are distinct types of uniqueness.
- 5: in base 3, digits (1,2), 1²+2²=5; the only central member of two twin pairs, (3,5),(5,7), because three consecutive odd numbers contain a multiple of 3. Also the pentagon/degree-2 Moore cycle and Fermat prime.
- 11: b=4 has radius 17 and zero two-digit fixed points, but eleven total; 11 is the ternary Golay length. The distinction is local sector versus whole fixed-point census.
- 17: 17=1³+2³+2³ in base 3, and 1²+4² in base 13; 17 is itself Fermat prime and φ(17)=16. It reappears as the actual digit in 293's base-138 two-digit certificate below.
- 30: 2·3·5 is the wheel used in the twin sieve, also the icosahedron/dodecahedron edge count, and φ(62)=30. The wheel excludes impossible residues, but cannot supply prime frequencies.
- 59: φ(59)=58 (another sequence term), σ(59)=60; (59,61) is a twin. Base 7 has precisely 49 three-or-more-digit invariants after removing six one-digit and four two-digit ones. 49=7² is a *count coincidence*, not a proof of a seven-vertex theory.
- 62: 2·31, where 31 is Mersenne; 62=3³+3³+2³=332 in base 4. It has the same 32-site Rule 90 support as 59 and 87 despite different integer factors.
- 58: 2·29, and 58=3²+7²=37 in base 17. 58:87=2:3, while 29 and 31 form a twin pair; neither 58 nor 62 is itself a permitted separation of two twin starts above 3.
- 88: decimal positives equal the 88 self-converse tournament classes on seven vertices computed by the radix archive (twisted Burnside partitions). Eighty-eight is not an isomorphism between decimal digits and tournaments; the repeated number is the reason to compare **fixed-point mechanisms**.
- 134: 2·67 and 134=2³+5³+1³=251 in base 7. 134:201=2:3 repeats the 58:87 ratio with a different prime factor.
- 87: 3·29, σ(87)=120=5!, and 87−11−2=74=2·37 actual three-or-more-digit catalog count.
- 201: 3·67. Removing the 12 trivial base-13 points gives exactly **189**, the independently checked [Paley seven-vertex Hamilton-path count](https://github.com/eliottcassidy2000/math/commit/7a58866fadb077b928a06bc95aaf8625ebe3953e). Removing the six two-digit points leaves 183. This improves the 88-only comparison by keeping the *sector* marked, but still no bijection between 189 cases.
- 103: twin of 101, and part of the prime quadruplet {101,103,107,109}; φ(103)=102. The base-14 catalog contains 90 nontrivial points despite having an empty two-digit sector.
- 202: 2·101, φ=100. Its half 101 is precisely the radius b²+1 for base ten and twin partner of 103. The corrected indexing matters: 203=7·29 would instead falsely add a third occurrence of the factor 29 (it is legitimate only as the zero-inclusive base-15 count). 
- 293: a genuine norm link, 293=17²+2²=2·138+17. The only multidigit base for this integer is 138, with digits (2,17). Euclid's primitive triple is (68,285,293). The occurrence of 17 as both earlier count and digit is exact; it does not predict the catalog size 293 in base 16.


For the exact circle (not a numerical echo), the two-digit sector has τ(b²+1)−2 solutions. Its split sibling has τ(n)−2 interior solutions for any odd n>1; both reflection and boundary matter. See full proof above. 