# 105: a primitive-frequency ambiguity and an odd tournament count

* [Three-axis binary collision](https://github.com/eliottcassidy2000/each-problem/commit/8e00e2c7775fd40524f2c05564a4daed423690fc): the ambient wheel has 3·5·7=105 sites. A sixteen-point product and a nonproduct have the same mass and all fully primitive Fourier coefficients. This is the number of available sites, not the size of either support.
* [Earlier seven-site tournament census](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L62423-L62427): 105 occurs among Hamilton counts divisible by seven for which the automorphism group is trivial. Its path count therefore also equals the orbit count there.

Numerical echo only. The same integer serves as a modulus in one construction and an orbit count in the other.

For a quick independent check of occurrence, start with i→j for i<j on 0,…,6. In lexicographic order on pairs with j>i+1, reverse exactly the entries at zero-based bit positions 1,3,4,6,7 (mask 218). Summing paths by last vertex gives H=105 and checking all 7! permutations gives only the identity automorphism.
