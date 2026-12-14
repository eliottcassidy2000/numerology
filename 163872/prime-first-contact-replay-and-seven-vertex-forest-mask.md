# 163,872: prime-row replay count and signed-forest bitmask

- The [prime first-contact parity note](https://github.com/eliottcassidy2000/math/commit/9faee32d06bed8256be7bf66d27b87cf24895845) reports 163,872 named contacts in its synthetic deterministic replay. This is not a count of contacts in real prime data.
- The [older seven-vertex attachment census](https://github.com/eliottcassidy2000/math/blob/dc0e2b01904771095b857b2247d4b089df07f6f2/05-knowledge/results/session146_carrier_primegame_20261103/carrier7/reps7.txt#L1317) has a representative signed linear forest with edge bitmask 163872 and sign −1. The [archive verifier](https://github.com/eliottcassidy2000/math/blob/dc0e2b01904771095b857b2247d4b089df07f6f2/05-knowledge/results/session146_carrier_primegame_20261103/carrier7/verify.cpp#L17-L21) reads and checks the mask/sign columns separately.

**Numerical echo only.** One is a total, the other a bitmask under a fixed edge order.
