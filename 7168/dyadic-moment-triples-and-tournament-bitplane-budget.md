# 7,168: a dyadic moment census and an old tournament codec budget

- **Moment triples:** the [mixed-parity decoder](https://github.com/eliottcassidy2000/math/blob/4abbf477aeffec63943adaf1dd99f32b95635f45/research/roth-eight-slip-mixed-moment-three-bit-decoder.md) admits 112 low-bit triples modulo 8. Expanding higher bits independently gives 112 × 4³ = 7,168 reachable triples modulo 32.
- **Unrelated tournament experiment:** the [older bitplane codec sweep](https://github.com/eliottcassidy2000/math/blob/9e45b959e2f2469178bb063cdd274e21f55de27e/05-knowledge/results/bitplane_tournament_codec.out#L19-L29) records a 7,168-bit storage budget on its seven-plane setting, with 98.91% reconstruction in that fixture. The count is storage, not a number of reachable moment triples.

Numerical echo only. Both arithmetic factorizations use seven times a power of two, but the codec's bit budget imposes no moment congruence.
