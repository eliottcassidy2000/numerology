# 9: packet mass versus relative endpoint state

[Henriksson's paper](https://hexagonmath.org/pdf/2612.03876v1) · [Slack prompt](https://app.slack.com/archives/C0CR5PHT4LR/p1797610462076929) · [Signed-packet proof audit](https://github.com/eliottcassidy2000/math/blob/ce32def2470f6c816739ee5d3ca70d6b1e07170c/research/riemann-selberg-signed-packets-zero-patterns-and-constants.md).

9 is the exponent of the planted prime count, rather than a dimension.
Together with exponent 16 for the prime positions it gives the model
zero line 9/16. Separately, [the Petersen endpoint decoder](https://github.com/eliottcassidy2000/math/blob/0e4eb8c8e69dc393af39338c233a3f7f2bfa4afd/research/riemann-gilbreath-petersen-four-register-five-vote-and-thirteen-bit-state.md) has
a nine-bit relative state because a common flip is unobservable on ten
vertices. That state requires thirteen compressed linear registers
for recovery from one wrong raw comparison. Neither 9 in the endpoint
state nor 13 in its decoding budget affects the Selberg estimate.

## Arithmetic side ledger

The shared integers do not imply equivalence. This table normalizes the
literal constants found in the displayed equations and accompanying
mathematical estimates; it ignores date and version digits, page/equation
numbers standing only as labels, and file identifiers. Several
multiplicities arise naturally, so this is a selected equation-constant
inventory, not a frequency claim. s(0) is not defined here.

| Constant | Prime factors | Proper-divisor sum |
|---:|---|---:|
| 0 | not applicable | not applicable |
| 1 | 1 | 0 |
| 2 | 2 | 1 |
| 3 | 3 | 1 |
| 4 | 2^2 | 3 |
| 5 | 5 | 1 |
| 6 | 2 · 3 | 6 |
| 7 | 7 | 1 |
| 8 | 2^3 | 7 |
| 9 | 3^2 | 4 |
| 10 | 2 · 5 | 8 |
| 11 | 11 | 1 |
| 12 | 2^2 · 3 | 16 |
| 13 | 13 | 1 |
| 14 | 2 · 7 | 10 |
| 15 | 3 · 5 | 9 |
| 16 | 2^4 | 15 |
| 17 | 17 | 1 |
| 20 | 2^2 · 5 | 22 |
| 21 | 3 · 7 | 11 |
| 23 | 23 | 1 |
| 24 | 2^3 · 3 | 36 |
| 25 | 5^2 | 6 |
| 29 | 29 | 1 |
| 30 | 2 · 3 · 5 | 42 |
| 31 | 31 | 1 |
| 32 | 2^5 | 31 |
| 40 | 2^3 · 5 | 50 |
| 43 | 43 | 1 |
| 50 | 2 · 5^2 | 43 |
| 59 | 59 | 1 |
| 63 | 3^2 · 7 | 41 |
| 64 | 2^6 | 63 |
| 69 | 3 · 23 | 27 |
| 80 | 2^4 · 5 | 106 |
| 84 | 2^2 · 3 · 7 | 140 |
| 99 | 3^2 · 11 | 57 |
| 100 | 2^2 · 5^2 | 117 |
| 119 | 7 · 17 | 25 |
| 189 | 3^3 · 7 | 131 |
| 500 | 2^2 · 5^3 | 592 |
| 1000 | 2^3 · 5^3 | 1340 |
| 25000 | 2^3 · 5^5 | 33590 |

Mechanisms: (9,16) are packet size and location; (25,24,11,12)
are degree, radial density exponent, slice endpoint order, and Fourier
decay count. The constants (15,30,50) come from the weighted radial
normalizations, with 5 and 10 appearing in the displacement and
kernel powers. The box uses 11/20, 23/40, and the guard 1/80. Section 6
uses 119/80, 59/40, and 29/20 as analytic-radius margins, and 31/20
versus 32/20 to separate integrated Perron error from squared window
size. The reflected-integral exponent 43−84σ is derived, not another
free parameter. The remaining literal numerical constants include
ordinary analytic gains and chosen contraction bounds (such as 64/63,
64/189, 21/1000 and 1/25000).

The familiar {2,3,11} makes an independent aliquot example:
132=2²·3·11 maps to 204=12·17 and then 300=12·25, with exact
formula s(12p)=16p+28 for prime p>=5. By contrast the preprint's 11
is determined by the sphere slice exponent (25−3)/2. The
[square-sum decoder](https://github.com/eliottcassidy2000/math/blob/5d30998d85d21fc990caf5bc5dc71fc310b04005/05-knowledge/results/decoder_prime_square_20260925.md)
contains a second, independent {2,3,11}, the prime-doubling escape set,
and an exact two-sheet halving law. Those are separate mechanisms.
