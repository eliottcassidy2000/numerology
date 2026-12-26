# 144: literal Ferrers conservation across 12-site additive cores

[Transfer 500](https://github.com/eliottcassidy2000/each-problem/commit/0c86c8eaf37efa287a8d6db992fb70b974925ad1) proves that any positive-integer n-set whose ordered Schur-triple deficit D is <=n/4 becomes, after gcd normalization,

    c_i=i+lambda_i, lambda_i nondecreasing nonnegative integers, sum lambda_i=D.

The missing differences correspond one-for-one to Ferrers cells (column label=missing integer, row label=upper endpoint). This gives a conservation identity

    T(C)+sum(C/gcd(C))=n².

For n=12 and D=0,1,2,3, the ordered Schur count and normalized sum are

    66+78, 65+79, 64+80, 63+81,

all EXACTLY 144. At D=3 the terms are 63=2^6−1 and81=3^4; at D=2 the first is64=8². The equality is forced by missing differences, not an unexplained coincidence. The exact shape counts are 1,1,2,3 for these four deficits; for n>=16, D=4 contributes p(4)=5. This is the ordinary partition sequence, not an extrapolated tournament-tiling sequence. A Ferrers column keeps the missing difference name; relabeling by the physical summand shifts the columns.

The standard zero-deficit AP maximum is in [Huczynska, Beyond Sum-Free Sets in the Natural Numbers, Theorem 3.1](https://arxiv.org/abs/1106.3421); the restricted-range partition conservation proof is self-contained in the transfer. It supplies a structural link to the historical Zeckendorf/Ferrers and 144/1440 discussions. It does not equate these partition shapes to tournament tilings or establish an implication about rotary attention, Pollock, Fermat or global Lonely Runner.
