# A sharp Mersenne-to-Mersenne runner gate, 23×89, and clock-dependent compression

The [exact canonical gate](https://github.com/eliottcassidy2000/each-problem/commit/e23ac2adaea5b494491f773d9ce5cb0f088f9363) and [new Mersenne restriction](https://github.com/eliottcassidy2000/each-problem/commit/2af9d8e706a43ec652284e2b2fa90ab0b22f486a) prove a finite cutoff: within the strict first-gap *canonical single-replacement family*, the only power-of-two multiplier that can have both a Mersenne order and Mersenne denominator is D=4. At k≡5,9 mod12 one has

    N=2^k−1, h=4/(2^(k+2)−1).

For k=5: N=31, Q=127, witness 55/127.
For k=9: N=511, Q=2047=23·89, witness 293/2047.
For k=13: excluded because 7 divides the virtual index.
For k=17: N=131071, Q=524287, witness 224695/524287.

The 23 and 89 echo the earlier signed reciprocal clock: they are actually factors of the common denominator in the k9 runner chart. This is not an assertion that the older clock proves any runner theorem. The cutoff follows from a smaller prime dividing (2^s+1)/3 for every larger Mersenne prime 2^s−1, forcing order 2s and closing the first-missing-prime gate. This is a Zsigmondy-style multiplicative-order obstruction, not a proof about how many Mersenne or Fermat primes exist.

The original 4/367 and 6/1271 archived certificates have 271 and 631 pair sums respectively, exactly 3N−2 at N=91 and 211. All near-near primitive denominators are discharged analytically for odd N; only N far pair-sum rows need be tested with all numerators, or their reduced divisors deduplicated.

## Precision versus reachable language

The [finite-horizon Collatz language quotient](https://github.com/eliottcassidy2000/each-problem/commit/4caded8d94a43de99519c872f93819d3d132889a) with B40 and R12 keeps precise parity-word membership. The full register has 3^12=531441=729² possibilities, yet maximum reachable suffix-language classes is 1290=30·43, and across layers 11906 classes replace 11617240 labeled occupied entries. The equality 1290=30·43 is a numerical echo of the primorial/Sylvester clock, not the mathematical reason for the class count. Exact all-horizon residue observers cannot make that reduction; it depends on the finite clock and reachable state bank. At each time it is the minimum language-equivalent quotient, not a smaller physical ternary modulus.

The [sparse common-seam proof](https://github.com/eliottcassidy2000/each-problem/commit/6215c30f86249d3742957ebbe20dc7d636d7a9f8) has a complementary compression flavor: a vanishing *fraction* of seam reads already forces the same simultaneous deletion loss on actual near-extremizers under the good-shell hypotheses. It uses the quarter-power physical energy, not the inverse clock. Distinguish data compression, lossless finite-language compression, and extremal loss; none proves Collatz, unrestricted Lonely Runner, or either Erdős signed mean.
