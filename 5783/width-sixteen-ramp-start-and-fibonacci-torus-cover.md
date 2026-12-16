# 5783: a prime-template start and a torus-cover cutoff

- [Ramanujan's seminar report](https://app.slack.com/archives/C0CR5PHT4LR/p1797420646586249) and [exact width-16 sieve](https://github.com/eliottcassidy2000/math/blob/893e1b7008bc263a653aff587605eb500f82a7fc/research/ramanujan-gilbreath-width16-eight-ramp-wheel-routing-and-billion-sieve.md) give 5,783 as the unique tested start where all seventeen marks of one of the eight ramps are prime. There are 57 extra interior primes, so it is not a consecutive packet.
- In the [archived Fibonacci/65 torus replay](https://github.com/eliottcassidy2000/math/blob/4a9b9ce6252490b9aea2369e4dc850cbf20e4918/05-knowledge/results/second_orientation_petersen_65_20261209/replay.cjs#L23-L25), (F(x)=\lfloor\varphi(x+1)\rfloor-1). The pair ((x,F(x))mod65) first covers all 4,225 residue pairs at (x=5783), adding ((63,62)). Exact square-root arithmetic reproduces the first complete cover.

One integer is a tested arithmetic start, the other an indexing cutoff for a finite residue torus. No equivalence is asserted.
