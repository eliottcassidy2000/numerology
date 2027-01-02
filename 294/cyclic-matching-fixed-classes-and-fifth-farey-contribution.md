# 294: self-converse cyclic matchings and the fifth Farey contribution

In the [S40 composite cross-block formula](https://github.com/eliottcassidy2000/each-problem/commit/2353a07f8a40fb64d168f35140dfa6a8af65b3c0), two marked cyclic cells of size 9 with matching cross-matrix have **294** self-converse ordinary classes. Specializing the formula gives a short check without listing permutations. With c=9/d, use

    S(d) = Σ_{i=0,…,⌊c/2⌋} c! d^i / ((c−2i)! 2^i i!).

There are i paired cosets with d choices per pair and one choice for each unpaired coset. Thus S(1), S(3), S(9) are 2620, 10 and 1, and their totient-weighted average is (2620+20+6)/9 = 294.

In [the AP₁₃ Farey-flank audit](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L23620-L23620), **294** occurs instead as the reduced denominator of the fifth contribution. The displayed decomposition checks as

    1/7 + 5/77 + 3/35 + 8/147 + 23/294 + 4/245 = 477/1078.

Here 294 = 6·7², coprime to the numerator 23. This is a numerical echo, not an identification: the first quantity counts fixed classes under an involution; the second denominator vanishes in the sense that 294 does not divide the total’s reduced denominator.
