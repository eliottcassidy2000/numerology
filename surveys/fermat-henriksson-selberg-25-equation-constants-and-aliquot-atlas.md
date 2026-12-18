# Henriksson Hexagon 2612.03876v1: equation constant atlas

Source: [actual 10-page PDF](https://hexagonmath.org/pdf/2612.03876v1), read December 18 2026; [author-linked roadmap](https://github.com/TauCetiProject/TauCetiRoadmap/commit/c04d95e135699b8ece448bc8d530823f307dbbea). The paper reports Lean verification of the *full axiomatic Selberg-class* theorem, not Dirichlet GRH. The formal files were not rebuilt here. Bibliographic dates, page numbers and theorem labels are not proof constants. 0 is the additive origin, the free empty coefficient convention and the parameter producing 1-X^25; phi(0) and finite aliquot sums of 0 are not defined here.

## Operative constants and why they occur

| Paper location | Constants in equations | Mechanism, not numeral coincidence |
|---|---|---|
| §1, Theorem 1.1 | 25,9,16,11/20,23/40,3,32,1/2,1 | degree 25; N^9 prescribed primes at scale N^16; 9/16 zero centers; 11/20 and 23/40 flank them symmetrically at distance 1/80, height cutoff 3; 32=2*16 bounds the center heights. |
| §1.2 | 4/5,17/30,1/10,99/100,3/5 | prime windows; Guth–Maynard corollary cited for 4/5. Weighted absolute convergence at 3/5 does not reach 9/16. The constants 3,4,5 are the Pythagorean legs/hypotenuse numerically, not a geometric proof. |
| §2.1 | 25,2,15,30,5,10,11,12,24,9 | r_n=n^(1/25)/N^2; weight r^(-15) corresponds to n^(-3/5), scale factor N^30. Unit sphere exponent (25−3)/2=11; 12 integrations by parts; radial density power 24; weighted integrals v^9 and v^10; error N^-5 and high-radius contribution N^-10. |
| §2.2 | 64,63,1/2,4/5,1/5 | norm cutoff 1/64 yields inverse norm 64/63 and smaller unit-coordinate norm 1/63; per-prime error O(p^-1/5 log p). |
| §3 | 24,25,1,−1,16,64/5,9,1/40,3/5 | P_t=1−tX+tX^24−X^25; t=−1 gives (1+X)(1−X^24); 16·4/5=64/5 controls the finite block; 9−16·3/5=−3/5 gives small norm. |
| §3.1–2 | 8,13,25000,63,500,69/5,15,14,21,1000,3,10,40,64,189 | ball 1/8; 2^-13 bounds p^-69/5 where 69=23·3; p^-15 sum <=2^-15+2^-14/14<1/25000; b=63/500 supports remainder 21/1000, Lipschitz 1/3; fixed point in 1/10 ball has Lip<=64/189 (189=3·63). Roadmap additionally writes 500/437=(1−63/500)^−1. |
| §4 | 25,24,4,2,50,3/5 | binomial divisor bounds, gamma slope 25/2, completion Q=(N^4/pi)^(25/2), theta reciprocal; local unit roots and archimedean degree are separate requirements. |
| §5 | 11/20,23/40,3,50,25,15,5,10,20,43,84,16/5,9/25,4,32,80 | Mellin scale N^(50sigma); 25−50sigma and 10−25sigma control the correction; 43−84sigma=50(1−2sigma)+9−16(1−sigma) controls reflected truncated main term; error N^(-16/5) there, N^(-5/2) overall. Cutoff ratio (25−16)/25=9/25; Rouché center distance 1/80 and lower bound 3−e. |
| §6 | 2,3,4,11/20,29/20,59/40,119/80,1/40,3/2,31/20,8/5,32/20,16,8,1/4 | positivity 3+4cos u+cos2u=2(1+cos u)^2; logarithmic derivative via nested discs and Cauchy radius; 31/20=1+11/20, strictly less than 8/5=32/20. Integrated Perron second-difference triangle yields at least x^(4/5)/(16 log x). |

The key arithmetic seam is **9+16=25**, but only **16<25<2·16**, 9/16∈(1/2,3/5), and 9<4·16/5 are needed for the single-block architecture. The new [multi-block proof](https://github.com/eliottcassidy2000/math/blob/18e6a47706bda42ed3bfa81c5de771b441bb3d30/research/fermat-henriksson-selberg-programmable-zero-lines-signed-aliquot-microcosm.md) replaces 9/16 by arbitrary finitely many target abscissae in (1/2,3/5), conditional on the source correction. Thus the Pythagorean equality is not a necessary hypothesis.

## Exact number cross-index

Columns: integer n, prime factorization, Euler totient, ordinary aliquot s(n)=sigma(n)−n, signed divisor transform T(n)=(id*lambda)(n), signed descent n−T(n). The final column is a different map, not ordinary aliquot. All are computed by exact factorization and geometric sums. Includes the integers in grouped equation constants above (and small indices used by the argument). The report is one cross-index, not independent proof of number-based analogies.

| n | prime factors | phi | s | T | n−T |
|---:|---|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 | 1 | 0 |
| 2 | 2 | 1 | 1 | 1 | 1 |
| 3 | 3 | 2 | 1 | 2 | 1 |
| 4 | 2^2 | 2 | 3 | 3 | 1 |
| 5 | 5 | 4 | 1 | 4 | 1 |
| 6 | 2·3 | 2 | 6 | 2 | 4 |
| 7 | 7 | 6 | 1 | 6 | 1 |
| 8 | 2^3 | 4 | 7 | 5 | 3 |
| 9 | 3^2 | 6 | 4 | 7 | 2 |
| 10 | 2·5 | 4 | 8 | 4 | 6 |
| 11 | 11 | 10 | 1 | 10 | 1 |
| 12 | 2^2·3 | 4 | 16 | 6 | 6 |
| 13 | 13 | 12 | 1 | 12 | 1 |
| 14 | 2·7 | 6 | 10 | 6 | 8 |
| 15 | 3·5 | 8 | 9 | 8 | 7 |
| 16 | 2^4 | 8 | 15 | 11 | 5 |
| 17 | 17 | 16 | 1 | 16 | 1 |
| 20 | 2^2·5 | 8 | 22 | 12 | 8 |
| 21 | 3·7 | 12 | 11 | 12 | 9 |
| 23 | 23 | 22 | 1 | 22 | 1 |
| 24 | 2^3·3 | 8 | 36 | 10 | 14 |
| 25 | 5^2 | 20 | 6 | 21 | 4 |
| 29 | 29 | 28 | 1 | 28 | 1 |
| 30 | 2·3·5 | 8 | 42 | 8 | 22 |
| 31 | 31 | 30 | 1 | 30 | 1 |
| 32 | 2^5 | 16 | 31 | 21 | 11 |
| 40 | 2^3·5 | 16 | 50 | 20 | 20 |
| 43 | 43 | 42 | 1 | 42 | 1 |
| 50 | 2·5^2 | 20 | 43 | 21 | 29 |
| 59 | 59 | 58 | 1 | 58 | 1 |
| 63 | 3^2·7 | 36 | 41 | 42 | 21 |
| 64 | 2^6 | 32 | 63 | 43 | 21 |
| 69 | 3·23 | 44 | 27 | 44 | 25 |
| 80 | 2^4·5 | 32 | 106 | 44 | 36 |
| 84 | 2^2·3·7 | 24 | 140 | 36 | 48 |
| 99 | 3^2·11 | 60 | 57 | 70 | 29 |
| 100 | 2^2·5^2 | 40 | 117 | 63 | 37 |
| 119 | 7·17 | 96 | 25 | 96 | 23 |
| 189 | 3^3·7 | 108 | 131 | 120 | 69 |
| 437 | 19·23 | 396 | 43 | 396 | 41 |
| 500 | 2^2·5^3 | 200 | 592 | 312 | 188 |
| 1000 | 2^3·5^3 | 400 | 1340 | 520 | 480 |
| 25000 | 2^3·5^5 | 10000 | 33590 | 13020 | 11980 |

## Structural bridges (and boundaries)

- **2,3,11:** on the intentionally specialized negative-prime local model, n=2,8,132 gives T=1,5,60 and signed descent=1,3,72. This is a literal consequence of the t=−1 Euler factor below exponent 24; these small primes need not themselves be negatively marked in Henriksson's actual construction. The path 132→72→37→1→0 is therefore a signed-model proof, not the ordinary aliquot sequence. Ordinary sigma(132)=336. Prior [level-11 and area-132 chart](https://github.com/eliottcassidy2000/math/commit/3b75ff0060317a0aa43720bb223095e7388345d3) has a distinct exact relationship 33^2+56^2=65^2 and area 924=7·132. Prior [octavian norm wheel](https://github.com/eliottcassidy2000/math/commit/044d33bd236e054f770e04f702a2e9155402b12d) uses the same primes with density 10/33 but the prime powers in the Euler product have a different meaning.
- **11:** exact spherical density exponent (25−3)/2, T(16)=11, and s(21)=11. The [old level-11 form](https://github.com/eliottcassidy2000/math/commit/3b75ff0060317a0aa43720bb223095e7388345d3) has Frobenius polynomial at prime 3 of discriminant −11; at 2 discriminant −4. These are genuine local identities but do not establish interchangeability of the local factors.
- **24,25:** adjacent exponents encode bypass and full cycle, respectively. 24 has aliquot sum 36=6^2, 25 has sum 6. The first 23 local power sums conceal the late change; [Hardy's orthogonal clock](https://github.com/eliottcassidy2000/math/blob/50ef343eabcf07fde093d9103a2f683ee091519b/research/hardy-henriksson-degree-25-orthogonal-clock-and-number-index.md) and [Weil's semicircle tournament](https://github.com/eliottcassidy2000/math/blob/36d835ab721c0802e314af9d29984aea302ec0e8/research/weil-henriksson-selberg-root-tournament-and-aliquot-marks.md) establish the finite read distinction. At the first negative local wrap exponent 24, the unnormalized signed descent fails; normalized signed factor is half-integral at 2.
- **60:** T(132)=60, and phi(99)=60. The earlier [positive aliquot slope intercept](https://github.com/eliottcassidy2000/math/commit/619490f80f1f7953cbf1e44009ae8a2855cec7d4) selects 60 by a primitive cyclotomic trace equality J_2(60)/12=192. These are distinct character sums, not evidence that the analytic zero mechanism follows from aliquot dynamics.
- **69,189,25:** signed descent gives 189→69→25→4→1→0. In the analytic proof 69/5 is instead the weight exponent on the p^24 shift; 64/189 is an operator contraction bound; 25 sets the degree. This is an exact arithmetic cross-index, not an analytic argument.
- **119,25,6:** ordinary aliquot gives 119→25→6→6. The disk radius 119/80 in §6 is a Cauchy safety margin; the geometric relationship between it and degree 25 is merely a number occurrence unless an additional map is specified.
- **43,50,84:** s(50)=43, T(64)=43; 43−84sigma comes from combining two analytic exponent terms, not this aliquot or signed divisor relation.
- **Square axes:** 9+16=25 are squared sides of 3,4,5, and 16=2^4, 9=3^2. The signed transforms T(9),T(16),T(25)=7,11,21 are the exact three-number outputs. In ordinary aliquot, 16→15→9→4→3→1→0 and 25→6→6. The source uses real-degree spherical symmetry, but these integer maps are separate.

Proof extension and the entire [five-shape signed descent](https://github.com/eliottcassidy2000/math/blob/18e6a47706bda42ed3bfa81c5de771b441bb3d30/research/fermat-henriksson-selberg-programmable-zero-lines-signed-aliquot-microcosm.md) retained in math; no unresolved major conjecture is recorded as proven merely from this index.
