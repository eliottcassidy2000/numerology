# 1536: a merger-order modulus and a bit-plane payload

- In the [fixed-gap Collatz strip sweep](https://github.com/eliottcassidy2000/math/blob/a9ba8957ee08017ea4ec5b79aad9880b48dec6c1/research/collatz-petersen-third-strip-exclusion-through-32.md), the smaller order in a distance-12 merger pair lies in the progression 297 or 1227 modulo 1536, depending on the signed rail. The modulus fixes which affine wrap-strip offsets can meet. It is not a count of cells or wraps.
- In the earlier [bit-plane tournament codec trace](https://github.com/eliottcassidy2000/math/blob/1ad353b1ca0bd74458612443ab968fcc104dbe6e/05-knowledge/results/bitplane_tournament_codec.out#L7-L16), representing six whole binary planes of a 16-by-16 board costs exactly 1536 bits, namely 6 × 256. This is the payload in the progressive value experiment, not an error-correction threshold. The later combined planes-and-layers section of that run did not finish.

Numerical echo only. Both numbers have the factorization 3 × 2⁹, but an additive progression modulus is not a memory budget. A useful separate question is which bits of the root congruence actually affect the strip-support census; the codec does not answer it.
