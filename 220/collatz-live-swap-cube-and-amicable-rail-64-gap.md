# 220: live swap cube and the amicable 20p rail

[Cauchy's marked Collatz cube](https://github.com/eliottcassidy2000/math/blob/4309ead3abc37a9d135b31052799cc3e96dc7bae/research/cauchy-collatz-swap-cubes-lower-ancestor-ternary-budget.md) gives the four-start minimum H_d=4+72·3^d with d strictly smaller odd ancestors and a live last ancestor. At d=1 this is 220. The baseline four-start cube, without either requirement, costs 64. The unrelated [archived aliquot rail](https://github.com/eliottcassidy2000/math/blob/41127e2f7ad39a85c018a5267cc8f0ae619d5c44/05-knowledge/results/aliquot_220_820_double_null_log_zeta_20261209.md) gives s(220)=284 and s(284)=220, also a difference of 64.

## Exact comparison within the prime-core rail

H_d=20p is possible only if d≡1 mod 4, since 18·3^d+1 must vanish mod 5. Then p=(1+18·3^d)/5. Whenever p is prime, p≠5 (these d give p≥11), and the divisor product gives s(20p)−20p = 2p+42. Therefore

    s(H_d) − H_d − 64 = (36/5)(3^d−3).

So on the prime-core subrail, d=1 is the unique live-cube cost whose aliquot increment reproduces the baseline cube's 64: H_1=220=20·11. Its partner 284=4·71 has proper divisor sum 220. This is a structural selection from two independent formulas, not an identification of the two dynamics.
