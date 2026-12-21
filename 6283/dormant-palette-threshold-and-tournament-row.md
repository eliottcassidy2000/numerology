# 6,283: a dormant-color threshold and a tournament row

- [Dormant-color rescue](https://github.com/eliottcassidy2000/math/blob/406a5d646a26f0313b0a460d8a3248181611159e/research/hadamard-gilbreath-crown-dormant-color-rescue.md): fixing 252 forbidden colors and residual width 10, balance first wins at 6,283 total colors. Write T_m(n)=binom(m+n−1,n). The exact numerator T_m(5)(T_m(5)+250)−251T_m(10) is −4,185,283,063,264,711,513,286,099,094 at m=6,282 and +32,243,253,119,993,007,766,722,011 at m=6,283. The linked proof shows the normalized comparison is strictly increasing.
- [Earlier 13-vertex tournament search](https://github.com/eliottcassidy2000/math/blob/48389544262b11fcda4767d650c631f889a9c5ee/05-knowledge/results/a038375_n13_16_s578.out): 6,283 is instead the bit-packed outgoing adjacency row for vertex 5 (zero-based) of the recorded witness. The mask has six set bits, and the complete listed row bank gives 3,711,343 directed Hamilton paths by subset dynamic programming. This verifies the witness, not global optimality.

**Numerical echo only.** One integer counts available colors in a width optimization; the other encodes six named arcs of a finite witness.
