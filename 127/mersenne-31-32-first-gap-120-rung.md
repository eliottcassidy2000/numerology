# 31, 32, 63, 127 and 120 — exact first-gap rung

For a 31-speed runner set {1,...,29,31,120}, the exact maximum clearance is 4/127, attained at 55/127 and its reflection. [Independent four-interval certificate and full single-replacement classification through 60](https://github.com/eliottcassidy2000/each-problem/commit/cbcff42f8ad210e58bdc44dae671b216093addf5); credit the original [Death-star S59b discovery](https://github.com/eliottcassidy2000/math/commit/5b4ab97be70bba7a9b2f1231fb053a1770972221).

Exact sequence of denominators: 32=2^5, 63=2^6−1, 127=2^7−1; the lower and upper first-gap boundaries are 1/32 and 2/63. The surviving value has exact gaps

- 4/127−1/32 = 1/(32·127) = 1/4064;
- 2/63−4/127 = 2/(63·127) = 2/8001.

The numerator 4 and denominator 127 form a Farey determinant-one pair with 1/32 since 4·32−127=1. The proposed earlier rung denominator 3N+2=95 has a factor 5, but the higher 4N+3=127 rung survives. The replacement x=4(N−1)=120=5! is also the full symmetric group order S5; that factor equality has no established group-theoretic role in the runner optimum. 127 is a Mersenne prime, not a Fermat prime. The geometric certificate comes from a literal singleton intersection, not from the primality of 127 by itself. Compare [adjacent Mersenne quantizer/cutoff register](https://github.com/eliottcassidy2000/numerology/commit/a030d1dae589a846bd0be34f52b598c091ca020b).

Another independent structural echo: the archived 3→5 transition of degree-two versus degree-three Moore targets asks when a new primitive structural class survives; here one arithmetic gate failing does not eliminate the next rung. No implication of the Moore graph question or the number of Fermat primes follows.
