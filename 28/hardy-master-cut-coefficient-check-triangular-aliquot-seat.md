# 28: triangular bank of coefficient checks

The master-cut replay compares one coefficient per j=1..n for n=1..7, so its number of checks is 28=binom(8,2). [Proof](https://github.com/eliottcassidy2000/each-problem/commit/12697da3a923736f90a478cd5f40379a14696a95).

Independent archive source: [S644 Vieta-perfect aliquot carriers](https://github.com/eliottcassidy2000/math/blob/2d0e3384419d0bd0b5cc9ea14fcdac7411b2cd2c/05-knowledge/results/vieta_perfect_aliquot_carriers_s644.out#L24-L33) places 28 at Euclid–Euler p=3, M=7, n=8, shell 15, aliquot fixed point s(28)=28. The shared triangular count is exact; the aliquot fixed-point property is not a property of the master polynomial or a consequence of the replay. The two constructions merely use the same triangular carrier.