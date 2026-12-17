# Armstrong base-count ledger (2 through 16)

[Owner’s seminar prompt](https://app.slack.com/archives/C0CR5PHT4LR/p1797550650011869) · [Math proof and replay](https://github.com/eliottcassidy2000/math/blob/af15a1bfbe0e3964774d6fa60841e0c6d28e04a8/research/narcissistic-base-census-quadratic-overlap-and-twin-deficit.md).

The sequence is a list of **base-by-base counts**, not a list of fixed points. Counting the rows in Winter’s table gives the supplied list with one correction: **base 15 has 202 positive fixed points, not 203**. Including zero would give 203 there, but would change every other base as well. The positive convention includes the b−1 single-digit fixed points. Source: [Dik Winter's original computation](https://www.deimel.org/rec_math/dik2.htm), independently indexed by base in [OEIS A161953 and cross-references](https://oeis.org/A161953/internal). The earlier [Armstrong/Farey chart](https://github.com/eliottcassidy2000/math/blob/445ab57eb84b820699ab9d70bfacb432b61546f6/05-knowledge/results/armstrong_farey_divisor_chart_20261201/README.md) gives the exact two-digit count τ(b²+1)−2. No high-digit census is being rerun here.

| Base b | Total | Total factored | Multi-digit | Gaussian norm b²+1 | Exactly 2 digits | At least 3 digits |
|---:|---:|---|---:|---|---:|---:|
| 2 | 1 | 1 | 0 | 5 = 5 | 0 | 0 |
| 3 | 5 | 5 | 3 | 10 = 2·5 | 2 | 1 |
| 4 | 11 | 11 | 8 | 17 = 17 | 0 | 8 |
| 5 | 17 | 17 | 13 | 26 = 2·13 | 2 | 11 |
| 6 | 30 | 2·3·5 | 25 | 37 = 37 | 0 | 25 |
| 7 | 59 | 59 | 53 | 50 = 2·5·5 | 4 | 49 |
| 8 | 62 | 2·31 | 55 | 65 = 5·13 | 2 | 53 |
| 9 | 58 | 2·29 | 50 | 82 = 2·41 | 2 | 48 |
| 10 | 88 | 2·2·2·11 | 79 | 101 = 101 | 0 | 79 |
| 11 | 134 | 2·67 | 124 | 122 = 2·61 | 2 | 122 |
| 12 | 87 | 3·29 | 76 | 145 = 5·29 | 2 | 74 |
| 13 | 201 | 3·67 | 189 | 170 = 2·5·17 | 6 | 183 |
| 14 | 103 | 103 | 90 | 197 = 197 | 0 | 90 |
| 15 | 202 | 2·101 | 188 | 226 = 2·113 | 2 | 186 |
| 16 | 293 | 293 | 278 | 257 = 257 | 0 | 278 |

## What is structural in the ledger

* The apparent equality of the base-13 and base-15 multi-digit totals (189 and 189) was a mixed zero-convention artefact. The corrected counts are 189 and 188; their two-digit strips have sizes 6 and 2, and the higher layers are 183 and 186.
* 62→58 and 134→87 show why totals should not be fitted by a monotone recurrence. Even the nontrivial subtotal can decline (55→50 and 124→76 respectively). A change of base changes the whole digit equation.
* Bases 2,4,6,10,14,16 are exactly the empty two-digit charts here, because the displayed norms are prime. Bases 4 and 16 are consecutive powers along the Fermat ladder, not standalone numerical coincidences. Base 16's 293 is thus 15 one-digit and 278 from higher ranks, with no two-digit contribution.
* Base 11's 134 has a **122** high-rank subtotal, equal to its norm b²+1. The counts have distinct definitions and the identity does not persist across bases. Decimal 88 has its own meaning as the complete positive census; it is not a claim that the value 88 is an Armstrong fixed point.

## The numerals can be read in two different ways

Fixing the *digit string* fixes the exponent and power sum, so solve one increasing base polynomial. In contrast, fixing the *integer value* asks to convert it afresh in each base; it is enough to check 2≤b≤N to require at least two digits. This is a finite exact screen not tied to Winter’s upper base limit.

| Displayed numeral | Literal decimal digit string as fixed point (base → integer value) | Bases where its integer value is a multidigit fixed point |
|---:|---|---|
| 1 | all b≥2 | none |
| 5 | all b≥6 | 3 |
| 11 | none | none |
| 17 | base 43 → 50 | 3, 13 |
| 30 | none | none |
| 59 | none | none |
| 62 | none | 4 |
| 58 | none | 17 |
| 88 | base 15 → 128 | none |
| 134 | base 8 → 92 | 7 |
| 87 | none | none |
| 201 | none | none |
| 103 | base 5 → 28 | none |
| 203 | base 4 → 35 | none |
| 293 | none | 138 |
| 202 (corrected count) | none | none |

Examples: literal 103 works in base 5 as 28, but integer 103 is never a multidigit fixed point. Literal 203 works in base 4 as 35, even though it is not the correct positive base-15 census. Integer 293 **is** a fixed point, but in base 138: its digits are (2,17) and 2·138+17=2²+17². Integer 17 works in both bases 3 and 13. Literal (88) in base 15 gives 128=8²+8², while integer 88 has no multidigit base witness. Crossovers between the two columns are exact; they are not assertions about prime distribution.


## A few independent archival joins

- **17**: a count for base 5 and also a prime factor of 132²+1 in the [prior Gaussian chart](https://github.com/eliottcassidy2000/math/blob/445ab57eb84b820699ab9d70bfacb432b61546f6/05-knowledge/results/armstrong_farey_divisor_chart_20261201/README.md).
- **59**: a base-7 count and the cost of an exact-slope 42-distance bank in the [modulus-20 readout proof](https://github.com/eliottcassidy2000/math/blob/d44da444d802ef49b5909a6e0dc2ca107de10ca7/research/gilbreath-mod-twenty-all-distance-ceiling-law.md). This is a numerical coincidence, not an equality of mechanisms.
- **88** and **89**: the positive and zero-inclusive decimal counts in Winter’s convention, not two close approximations. The correction from 203 to 202 in base 15 is the same convention distinction, but mixing it in only that base is invalid.
- **58 and 87** share the odd part 29 with multiplicities two and three; **134 and 201** similarly share the part 67. These are term factorizations, not relations among the digit equations.