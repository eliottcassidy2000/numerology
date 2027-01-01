# 167960: the speed subset count equals a marked Catalan comparator

[Folded speed search, eleven-core census](https://github.com/eliottcassidy2000/each-problem/commit/326574994f345321d5e063806b3c77a7e9cd4833) examines all 11-subsets of 1,…,20 before checking odd outsiders. There are binom(20,11)=167960 of these cores, not that many extremizers.

The [earlier (2,3)-Catalan triangle output](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/catalan_triangle_23.out) has (n−2)C_{n−2}=167960 at n=12. This is the comparator, **not** the observed mixed entry T=293930.

The equality between these otherwise unrelated calculations persists: binom(2m,m+1)=m C_m, where C_m=binom(2m,m)/(m+1). A literal bijection writes the chosen set as m+1 up-steps and m−1 down-steps. Prepend one down-step to obtain a length-(2m+1) word of net +1 with a distinguished down-step at its start. Rotate to the unique strictly positive cyclic representative (start after the last minimum among the proper prefix sums). Delete its initial up-step to get a Dyck path with one marked down-step. Conversely prepend an up-step to the marked path, rotate to start at its marked down-step and delete that step. No sign or speed constraint is transferred by this count.
