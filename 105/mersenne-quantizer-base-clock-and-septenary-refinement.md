# 105: 7×15 quantizer clocks and their septenary lift

The 3-bit and 4-bit grids have denominators 7=2³−1 and 15=2⁴−1. Their common odd product 105 has binary multiplicative period 12. More generally Q_h=15·7^h, h>=1:
- ord_Q(2)=12·7^(h−1)
- ord_Q(8)=4·7^(h−1)
- ord_Q(16)=3·7^(h−1).

Proof: ord_7(2)=3 and v_7(2³−1)=1, so the binomial expansion (or LTE) gives ord_(7^h)(2)=3·7^(h−1). Mod 15 the order is four. CRT combines by lcm, and taking third and fourth powers divides the order by gcd with 3 and 4. Exact replays (h,Q,orders of 2,8,16): 1,105,12,4,3; 2,735,84,28,21; 3,5145,588,196,147; 4,36015,4116,1372,1029; 5,252105,28812,9604,7203; 6,1764735,201684,67228,50421.

At h=1 the two powered clocks have coprime periods 4 and 3, so recording both gives all 12 pairs. At height h the common phase has order 7^(h−1); simultaneous pairs are exactly the 12·7^(h−1) pairs whose step counters agree mod 7^(h−1), not the product 12·7^(2h−2). This follows from the generalized CRT on the step index. This is a literal clock attached to the scalar denominator grids, not a claim about attention quality, a particular implementation, or a proof of Collatz.

[New gate estimate](https://github.com/eliottcassidy2000/each-problem/commit/ec8a6dc1d61f0d8e7fa49cff7ad0ea479656630e): unmarked improperness tower has limiting fraction 1/7 per rung, whereas this clock grows by 7 per rung. Different inversely related scale laws. [Historical Lucas/Mersenne return separation](https://github.com/eliottcassidy2000/math/commit/3e81b8657650234674de4893aa3acfe6108a29ac) and [Gilbreath top-height Lucas wheel](https://github.com/eliottcassidy2000/math/blob/670a0b949f3349381c434e275497e04e27be96fa/research/littlewood-gilbreath-top-height-lucas-wheel-transfer.md) give distinct prior uses of the clock and of 105. The aliquot Hamilton count at 105 and its independent exact-order trace test are already indexed separately. The equality of numerical labels does not transfer those results.

A further exact echo: at h=6 the base-16 clock has period 50,421=3·7^5. The unrelated [13-runner order-five live-mass moment LP](https://github.com/eliottcassidy2000/each-problem/commit/330d08ad522ffffff849f626a203280fab903f36) has reduced value 6442/50421, with dual roots 1,2,3,5,6. The common denominator here is an arithmetic coincidence, not a reduction between the integer moment problem and the modular clock.
