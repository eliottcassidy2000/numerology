# 98,304: odd verifier gaps and a Golay–Leech shell

- The [sampled exact-level spectrum](https://github.com/eliottcassidy2000/math/blob/bca5c77a9a668bd111501ea57024ffa96b1939c1/research/heraclitus-interval-verifier-sampled-gap-census.md) for interval generators q through q+D with q=131,072 and D=65,536 has 98,304 odd gaps: its two rows contain 65,536 and 32,768 odd gaps. The neighboring even count is 98,302.
- The [older Golay–Leech construction](https://github.com/eliottcassidy2000/math/blob/79775b78b7478fdcda1b9d63d25ac763d76136fe/04-computation/experiments/paley_golay_leech_moonshine_20261018.py) produces 98,304 minimal vectors of shape (3,1^23) up to signs and the common scaling. The count is 24·2^12: choose the distinguished coordinate and the binary Golay codeword controlling the signs. [The replay](https://github.com/eliottcassidy2000/math/blob/79775b78b7478fdcda1b9d63d25ac763d76136fe/05-knowledge/results/paley_golay_leech_moonshine_20261018.out) confirms this shell among all 196,560 minimal vectors.

Numerical echo only. The dyadic split of gap rows is not the Golay sign code, and the two counts do not identify symmetry actions.
