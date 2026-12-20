# 3840: coefficient classes and signed permutations

In [Neményi’s signed Brier closure](https://github.com/eliottcassidy2000/math/blob/6c874f17619279f256bc6f68e4e11c79d1219fd3/research/nemenyi-brier240-no-auxiliary-modulus-obstinate-closures.md), the 18-guard support has 3,840 distinct coefficient classes after translation, inversion and the admissible sign flips. Each of the three fixed 19-guard supports separately gives the same count.

The [older Worpitzky/type-B experiment](https://github.com/eliottcassidy2000/math/blob/1a41fbaff571f6d300556f0e9d32102d9a09a267/05-knowledge/results/worpitzky_F_typeB.out) independently records 3,840 as the sum of [1,237,1682,1682,237,1], the descent distribution for signed permutations of five symbols. Counting directly gives 5! permutations and 2^5 independent symbol signs. The archive labels this polynomial by m=6, one more than its degree.

Numerical echo only: the signed-permutation count does not encode which congruence classes survive the Brier cover. The Brier signs are constrained blocks, not five independently signed symbols.
