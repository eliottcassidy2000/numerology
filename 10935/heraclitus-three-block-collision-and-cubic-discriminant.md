# 10935: three-block collision denominator and a cubic discriminant coefficient

- In the [three-block repunit mixing window](https://github.com/eliottcassidy2000/math/blob/0a128cb36805159fecc8c6548298884ab3f83686/research/riemann-hardy-mersenne-sharp-mixing-window-any-fixed-block-count.md), the limiting chi-square defect at critical scaled bias c is exp((128/10935)c⁶)−1. The denominator comes from the stationary carry parity and the normalization from Bernoulli bias to total histogram excess.
- Independently, the [THM-4008 symbolic certificate](https://github.com/eliottcassidy2000/math/blob/6a6fd6eb699a5925ac04f1472ac723cddd76386d/04-computation/jc2_pure_p_residual_reduction_thm4008.py) has the factor 7396 Q² − 7340 Q + 10935 in its live cubic discriminant support. It is the constant coefficient of a quadratic factor in a resultant, computed from z(Q−h(z))(Q+1−h(z)) with h(z)=6z−(16/3)z²+(2752/135)z³.

The numerical equality does not identify distributions or discriminants. The second occurrence is in a normalized algebraic family, not a prime or residue mixing estimate.
