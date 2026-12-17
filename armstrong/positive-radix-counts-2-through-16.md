# Positive Armstrong counts in bases 2–16: counts used as specimens

The second column below is independently tabulated in [Dik Winter's base-by-base listing](https://www.deimel.org/rec_math/dik2.htm). Treat each count C_b as a decimal integer, read it in the base it counts, and apply the sum of its digits raised to the number of digits. The last two columns are direct arithmetic, not a second enumeration. The [main proof note](https://github.com/eliottcassidy2000/math/blob/6cccfd546ceaa7f2ad48571989cac95b8e5830bb/research/armstrong-radix-counts-blind-digit-wheel-and-twin-proof-dictionary.md) gives factorizations of all the counts, the two-digit decomposition, and the exact blind factors of the digit wheel.

| Base | Positive count | Count's own-base digits (entries in decimal) | Power-sum reading |
|---:|---:|:---|---:|
| 2 | 1 | 1 | 1 |
| 3 | 5 | 1,2 | 5 |
| 4 | 11 | 2,3 | 13 |
| 5 | 17 | 3,2 | 13 |
| 6 | 30 | 5,0 | 25 |
| 7 | 59 | 1,1,3 | 29 |
| 8 | 62 | 7,6 | 85 |
| 9 | 58 | 6,4 | 52 |
| 10 | 88 | 8,8 | 128 |
| 11 | 134 | 1,1,2 | 10 |
| 12 | 87 | 7,3 | 58 |
| 13 | 201 | 1,2,6 | 225 |
| 14 | 103 | 7,5 | 74 |
| 15 | 203 | 13,8 | 233 |
| 16 | 293 | 1,2,5 | 134 |

## Matches, failures, and unrelated occurrences

* **1 and 5** are the only two self-hits in this range: 1 is the trivial binary count and specimen, and 5=12 in base 3 with 1²+2²=5. The two next counts, **11 and 17**, both read out **13**: 11 has digits (2,3) in base 4 and 17 has (3,2) in base 5, so the pooled square sum forgets the order and the source base. The values 5,11,17 form a 6-step prime progression as integers; this does not model the original radix counts as prime events.
* **87→58** and **293→134** are the only nonconstant returns to the *set* of 15 listed counts. The first is 7²+3² at base 12; the second is 1³+2³+5³ at base 16. If the next step switches to the radix indexed by the new count, they give 87→58→52 and 293→134→10, then leave the set. The radix-switch rule is part of this experiment; it is not the usual fixed-base Armstrong dynamics.
* **88** counts decimal Armstrong positives and seven-vertex self-converse tournament classes. The [archive computes both carriers separately](https://github.com/eliottcassidy2000/math/blob/553dd1014cab558bf86b8a072a21570b11cf13b1/05-knowledge/results/radix_carry_moments_and_tournament_orbit_dictionary_20261205/README.md): digit-histogram replay bears no equality of mechanisms with twisted Burnside.
* **58, 62** straddle **60**, their mean; neighboring bases do not order these counts. **59** is a prime between 58 and 62, not a prime gap in the census. **201 and 203** are both composite and have the same 189 nonsingletons after removal of their respective one-digit baselines. **103** is a count here and a Hamilton-path count at star set {3,5,6,9} in the [near-100 toothpick and signed comparison work](https://github.com/eliottcassidy2000/math/blob/6bea75d9c3cb7b9354aafe9d642a1556e4a5a489/research/k4-toothpick-chan-pak-and-signed-partner-read.md). None of those equalities or near equalities transfers a prime estimate.
* **293** is prime as a tally; **257** is prime as the value of 16²+1, which rules out every two-digit hexadecimal specimen. Hence the largest tally of this range is not driven by the two-digit Gaussian-integer sector.

The useful dictionary is a loss-of-mark test: the 11/17 alias disappears when the positional read is retained, just as the [positive-lag twin-pool test](https://github.com/eliottcassidy2000/math/blob/0dd84f8f342402fa89d39e96ef4e84198eb74300/research/hardy-littlewood-positive-block-pools-parity-rigidity-and-sharp-noise.md) must retain mixed parity after removing a common clock. This comparison does not prove cancellation on actual primes.
