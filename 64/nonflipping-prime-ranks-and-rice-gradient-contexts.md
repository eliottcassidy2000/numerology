# 64: prime rank alignment and independent coding contexts

- [Littlewood's public rank-bridge note](https://github.com/eliottcassidy2000/math/blob/0b04caccfa5915e69a804cbd10ecf62b1d9d5426/research/littlewood-gilbreath-cap-six-binary-cooling-depth118.md): for a putative height-two cap-six cone in the stated long-window range, the prime colors obey (b_{i+64}=b_i) wherever both ranks occur. The proof uses ((1+S)^{64}=1+S^{64}) in characteristic two, and the zero-row constraint rules out a common complement.
- [March TIC image codec source](https://github.com/eliottcassidy2000/math/blob/19d6abe14eca2d1f12400d00ab121e7fdfb7a001/04-computation/tc.html): the adaptive Golomb–Rice code allocates `new Float64Array(64).fill(4)` for its gradient contexts. The contexts classify local image neighborhoods to choose the residual code parameter, rather than imposing any period on the input.

Coincidence, not an implication: rank displacement and number of predictor contexts are different measurements.
