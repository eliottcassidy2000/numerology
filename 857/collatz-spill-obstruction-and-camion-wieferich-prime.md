# 857: a Collatz chord veto and a base-two Fermat quotient

- Gauss's [joint square-chord result](https://github.com/eliottcassidy2000/math/blob/93d5cf7a30bdaba3663eb0b770c99aef213c205e/research/collatz-cooling-joint-square-chord-odd-veto-and-even-pell.md), discussed [in the proof thread](https://app.slack.com/archives/C0CR5PHT4LR/p1797491613371879), uses 857 as the prime that freezes a nonsquare chord on the one-cooling spill after five initial odd shortcuts.
- The unrelated [Camion/Wieferich residue archive](https://github.com/eliottcassidy2000/math/blob/5ba04d7f119a0a629bdd84dae3960e8a2dc769d1/04-computation/experiments/camion_wieferich_20261021/camion_residue_2000.out) records q₂=176 at p=857. Direct modular exponentiation gives 2^856≡150833=1+176·857 modulo 857², so this is an explicit nonzero base-two Fermat quotient in that catalog.

No implication is asserted between the quadratic obstruction on the chord and the congruence modulo the prime square.
