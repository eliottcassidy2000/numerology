# The characteristic-two Mersenne fiber and the Rule 90 inverse denominator

[Full fiber laws](https://github.com/eliottcassidy2000/each-problem/commit/82b60acaf5866b9531cafd8b3cbbc9250f5438e6) and [all-depth inverse pairs](https://github.com/eliottcassidy2000/each-problem/commit/7dca6bf387f9d14b236cefacb3736849916b6bf8) concern the published three-dimensional Alpöge–Fable polynomial map, not the user's attention formula or an assertion about the plane conjecture.

## 7,15,31,63,127: literal exceptional fibers
Over F_(2^k), exactly one target (the origin) has 2^(k+1)−1 preimages. Also 2(2^k−1) targets have 2^k−1 preimages (for k=1 this bin coalesces with singleton). The actual observed q=4,8,16,32 counts are:
|q|missed|singletons|q−1 fibers|unique largest fiber|
|--:|--:|--:|--:|--:|
|4|18|39|6 of size 3|7|
|8|98|399|14 of size 7|15|
|16|450|3615|30 of size 15|31|
|32|1922|30783|62 of size 31|63|

For q=4, q³=64 is literally the source and target cardinality; for q=8, q³=512. The odd prime family instead has only 0,1,3 preimages and N3=(q−1)(q²+2)/6, except characteristic 3 where N3=q²(q−1)/6. The two strata cannot be unified by pretending determinant -2 is a unit in characteristic 2.

## Rule 90 and the actual inverse coefficients
At paired total degrees 2n−1 and 2n, explicit inverse coordinates have coefficients C=binom(2n,n)/4^n and -3C/(2n−1). The 2-adic valuation of both is s2(n)−2n. Their dyadic denominator in lowest terms is 4^n/2^s2(n). The denominator of the second may have an extra odd factor (which does not affect that valuation). Rule 90 row n from a single seed has exactly 2^s2(n) live cells. Thus its count is the factor cancelled from the common 4^n dyadic denominator.

|n|Rule 90 live cells|dyadic valuation|
|--:|--:|--:|
|3|4|-4|
|5|4|-8|
|7|8|-11|
|8|2|-15|
|15|16|-26|
|16|2|-31|
|31|32|-57|
|32|2|-63|
|63|64|-120|
|64|2|-127|

At n=2^k, the dyadic valuation is -(2^(k+1)−1), exactly the negative of the large-fiber cardinality over F_(2^k). This is an equality of two exact arithmetic quantities for the *same polynomial map* but arises from two different mechanisms: degeneration of the literal finite-field fiber versus p-adic cancellation in an inverse branch. It neither establishes a bijection between them nor claims anything about actual attention performance. At n=2^k−1 the count 2^k is the full Sierpiński row. Compare the prior [K-ladder sister dyadic grids](https://github.com/eliottcassidy2000/numerology/commit/19ca132bbe7bc275132eab8dafd52f411974d7b0), and the peer's [Bott trace/matrix precision split](https://github.com/eliottcassidy2000/each-problem/commit/e04c5aef7e3f5ce045cf22695ef71565a9cb4589); these are related precision clocks, not the same theorem.
