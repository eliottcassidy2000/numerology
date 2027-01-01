# 57344: exhaustive split count and shifted dyadic cut

In the [affine P5 boundary check](https://github.com/eliottcassidy2000/each-problem/commit/96590505949fb1e0e6b478a6bd6186ea11168a0f), all binary 3-by-4 matrices and every ordered nonempty proper split of four input coordinates give 2^12 · (2^4 − 2) = 57344 tests. The ordering of the two shores matters to that count.

In the [earlier deep Gilbreath certificate](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/research/gilbreath-prime2-deep-anchor-65536-double-weight.md), 57344 is the third offset in a width-65536 Pascal window: 8388608 + 57344 = 8445952, the threshold for the 3906-driver row. It is an offset, not the number of forced entries.

This numerical echo has two different normalizations. Doubling the range by a high binary digit in the shift example is not the same operation as adding one independent matrix entry in the split problem, despite the shared factor 2^12.
