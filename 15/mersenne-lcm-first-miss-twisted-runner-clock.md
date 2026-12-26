# 7, 15, 31, 63 — Mersenne masks and the first missing modulus

**Exact arithmetic connection, not a proof of any unrelated conjecture.** For K=2^r−1, L an odd multiple of lcm(1,...,K), the least positive modulus ≥2 that fails to divide L is exactly 2^r. Every smaller modulus divides L, and v₂(L)=r−1. For the fixed 12-speed carrier with one even L and the 11 odd speeds {1,17,19,23,29,31,37,41,43,47,53}, the *entire* reciprocal-time floor is 2^(−r), whereas the actual optimum is L/[2(L+53)] once L+53>53². [Proof and exact comparisons](https://github.com/eliottcassidy2000/each-problem/commit/249de239cd140d96e8222975d200672fcd5dcf4c).

| Mask K | First missing modulus | Example L |
|---:|---:|---:|
| 7 | 8 | 2940 |
| 15 | 16 | 360360 |
| 31 | 32 | 72201776446800 |
| 63 | 64 | 591133442051411133755680800 |

Every binary all-ones mask becomes a single high bit on adding one. This is literally the next power-of-two slot in the divisor register. Contrast the adjacent scalar grid and dyadic cut mechanism: the number of levels in a b-bit endpoint-inclusive quantizer is 2^b, but the number of intervals is 2^b−1. At successive depths the interval counts 7,15,31,63 become 8,16,32,64 in the cutoff register. The quantitative clearance, by contrast, tends to 1/2 while its reciprocal read tends to zero. The common binary arithmetic is exact, but the respective quantizer, circle, and modular divisor operations are different.

The K=15 carrier also gives L=360360=8·9·5·7·11·13; both the 8/9 pair familiar from signed Collatz blocks and the 5·7=35 product appear as factors. This is a factorization coincidence, not a Collatz dynamical identity. The older [Collatz signed-table quotient spectrum](https://github.com/eliottcassidy2000/abstract-structures/blob/main/abstract-concepts/collatz-signed-table-overlap-and-return-quotient-spectrum.md) illustrates why a quotient observer does not determine the whole transport. At the literal new peak the reduced denominator is 360413, numerator 180206, and clearance 180180/360413. The 16-cutoff therefore cannot identify the true maximum phase.

Source: [Death-star S58i](https://github.com/eliottcassidy2000/math/commit/cc8cbbff51d0e7512069f049f30ff6b5f63cd7b0), which proposed a distinct-scale pigeonhole. One common even clock defeats that pigeonhole while leaving the true clearance large. No claim about actual restrictive LRC extremizers, Fermat-prime finiteness, or measured attention performance.

## Independent live numerical echo

A [peer report on physical pentagon-defect support](https://app.slack.com/archives/C0CR5PHT4LR/p1798283415212439) gives exact minima 16,32,64 for polygon sizes 10,11,12 respectively, with 15,11,3 minimizing classes. Those values arise from elementary four-set extensions and Catalan gap weighting, with a lower-bound argument excluding other cycle classes at those sizes. The divisibility cutoff in the present card gives the same three powers of two at K=15,31,63. This is a coincidence of independently constructed scales; the pentagon result is a peer-reported finite theorem, not an independently audited all-size minimum. It is not obtained by quantizing the circle.
