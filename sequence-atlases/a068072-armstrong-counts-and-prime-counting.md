# A068072: Armstrong counts, divisor charts, and a solved local-factor model

## What the numbers count

The terms in [A068072](https://oeis.org/A068072) count **positive** Armstrong numbers in bases 2 through 16. The base-15 term is **202**, not 203; 203 is the base-15 total if zero is added. Adding zero consistently adds one to *every* term. The tally below is from [Dik Winter’s original enumeration](https://www.deimel.org/rec_math/dik2.htm); each of its listed numerals was checked by exact integer arithmetic against the digit-power equation, and the base-15 positive count is independently recorded in the [OEIS list A161952](https://oeis.org/A161952). This verifies the listed values, not a fresh proof that the exhaustive census omitted none.

| Base b | Total | Factorization of total | One digit | Two digits | ≥3 digits | Nontrivial terminal-zero pairs | Max digits | b²+1 |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| 2 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 5 |
| 3 | 5 | 5 | 2 | 2 | 1 | 0 | 3 | 2·5 |
| 4 | 11 | 11 | 3 | 0 | 8 | 1 | 4 | 17 |
| 5 | 17 | 17 | 4 | 2 | 11 | 1 | 14 | 2·13 |
| 6 | 30 | 2·3·5 | 5 | 0 | 25 | 4 | 18 | 37 |
| 7 | 59 | 59 | 6 | 4 | 49 | 4 | 23 | 2·5^2 |
| 8 | 62 | 2·31 | 7 | 2 | 53 | 4 | 29 | 5·13 |
| 9 | 58 | 2·29 | 8 | 2 | 48 | 10 | 30 | 2·41 |
| 10 | 88 | 2^3·11 | 9 | 0 | 79 | 8 | 39 | 101 |
| 11 | 134 | 2·67 | 10 | 2 | 122 | 10 | 45 | 2·61 |
| 12 | 87 | 3·29 | 11 | 2 | 74 | 6 | 51 | 5·29 |
| 13 | 201 | 3·67 | 12 | 6 | 183 | 12 | 61 | 2·5·17 |
| 14 | 103 | 103 | 13 | 0 | 90 | 4 | 64 | 197 |
| 15 | 202 | 2·101 | 14 | 2 | 186 | 10 | 67 | 2·113 |
| 16 | 293 | 293 | 15 | 0 | 278 | 19 | 73 | 257 |

Terminal-zero pairs here count nontrivial fixed points ending in 0 whose terminal digit may be changed to 1, giving the next fixed point. The [Dec. 1 digit-power work](https://github.com/eliottcassidy2000/math/blob/445ab57eb84b820699ab9d70bfacb432b61546f6/05-knowledge/results/armstrong_farey_divisor_chart_20261201/README.md) proves this is the only mechanism for a nontrivial consecutive pair. It also forbids any positive even shift up to b between nontrivial fixed points in even base. Thus base 10 has 88 positive points and eight nontrivial +1 pairs but no nontrivial +2 pairs: “88” cannot be used as evidence for real twin primes. In contrast, the twin problem requires the marked arithmetic relation p and p+2, not just two points in a count.

The totals rise and fall mostly in their long-digit layer. The 62→58 drop has two-digit count 2 on both sides and long counts 53→48; the 134→87 drop likewise has two-digit count 2 on both sides, while the long counts fall 122→74. No single divisor clock explains the full sequence. The prime totals 5, 11, 17, 59, 103 and 293 are merely prime **cardinalities**; the shared prime factors 29 in 58 and 87, and 67 in 134 and 201, are shared numerals only. The 31 in 62 and 101 in 202 likewise are not identifications with the project's separate mod-31 and 101-prime mechanisms. One genuine base-10 appearance of 101 is in the *other column*: 10²+1=101 is prime, so there are no two-digit decimal Armstrong numbers. The base-16 Fermat input 16²+1=257 gives the same two-digit obstruction, even though that base has 293 positive points.

## A part of the sequence with a real prime-counting dictionary

For two digits u,v the fixed-point equation is u(b−u)=v(v−1). The [prior Farey/Gaussian divisor chart](https://github.com/eliottcassidy2000/math/blob/445ab57eb84b820699ab9d70bfacb432b61546f6/05-knowledge/results/armstrong_farey_divisor_chart_20261201/README.md) gives exactly τ(b²+1)−2 such numbers. It retains a marked proper divisor, with complement corresponding to u→b−u. In particular the earlier base-132 example really does realize the p²qr divisor chart, because 132²+1=5²·17·41. This is an exact transfer from the [archived p²qr folded divisor plane](https://github.com/eliottcassidy2000/math/commit/ea44263007b02dc5052521b4346844794bf6e033), not a prediction from factorizing the total in A068072.

One can go beyond the finite tally: **the two-digit layer has an elementary local-to-global mean**
```
Σ_(2≤b≤X) [τ(b²+1)−2] = (3/π) X log X + O(X).
```
This is the classical quadratic divisor mean interpreted in the digit chart, not a claimed new divisor theorem. Let ρ(d) count roots of x²≡−1 mod d. Since b²<b²+1<(b+1)² for b≥1 and b²+1 is not a square, pair each divisor with its complement and count the smaller one:
```
Σ_(b≤X) τ(b²+1) = 2 Σ_(d≤X) Σ_(d≤b≤X) 1_(d divides b²+1).
```
The inner sum is Xρ(d)/d+O(ρ(d)). The Euler factors of ρ are the factors of ζ(s)L(s,χ₄)/ζ(2s): an odd prime 1 mod 4 has two roots at every positive power, a prime 3 mod 4 has none, and 2 has one root mod 2 but none at higher powers. Equivalently ρ is the convolution of 1*χ₄ with the Möbius function supported on squares. The usual hyperbola split, using bounded partial sums of χ₄ on the shorter side, gives Σ_(n≤Y)(1*χ₄)(n)=L(1,χ₄)Y+O(√Y). Summing over squares gives Σ_(d≤X)ρ(d)=(3/(2π))X+O(√X log X), since L(1,χ₄)=π/4 and ζ(2)=π²/6. Partial summation proves the stated mean. This arithmetic step succeeds because each marked root class is counted among **all integer bases** with error at most one.

The odd/even refinement makes the distinction visible. For even b the divisor 2 cannot occur; for odd b, v₂(b²+1)=1. In the above smaller-divisor sum, each odd d splits its base roots equally between the two base parities up to O(ρ(d)); each even d goes only to the odd bases. The local factor at 2 in the root Dirichlet series evaluated at 1 is 1+1/2. Thus the leading odd-base coefficient in the *sum over all bases up to X* is 2/π, the even-base coefficient is 1/π. In particular the odd bases have twice the average two-digit count to leading order. This is an arithmetic consequence of the local factor, not a fit to the 15 totals.

## What carries over to the Hardy–Littlewood triangle deficit

The digit model is a solved instance of **keep the marks, expand local congruences, then count actual lifts**. It tells us exactly why the local factor and quotient stage can be right without the desired arithmetic conclusion. In the twin–twin problem, the marks are (p,p+2,q,q+2) and the separation q−p. The [parallel-quadruple reduction](https://github.com/eliottcassidy2000/math/blob/18b975f1572787ac7538ddfabfc41dc9b765d951/research/hardy-littlewood-triangle-deficit-from-almost-all-parallel-quadruples.md) and [far-edge local-factor estimate](https://github.com/eliottcassidy2000/math/blob/d80edf3f9fc4cb2ceba66c6c2b497d7d2cded49a/research/littlewood-hardy-littlewood-far-edge-polylogarithmic-series-error.md) already control the local singular series. The step corresponding to the inner sum is no longer counting ordinary integers in a residue class: all four marked affine values must be prime at once. The digit proof does not provide that asymptotic, and more precise numerology or local density cannot substitute for it.

There is also a useful warning from the older [marked Bott doubling clock](https://github.com/eliottcassidy2000/math/commit/8ee13e71f68aed5d2cf78c50dd4e42897061bfed): a matching scalar phase may forget the integral mark. The total number of Armstrong points forgets their digit lengths and their divisor chart; the full log-scale count of candidate separations can likewise forget the marked correlation. The [totally positive Farey rectangle work](https://github.com/eliottcassidy2000/math/commit/130612989a4d3a731bc1eed7a4b7900d3c304188) is another example where a named rectangle carries the operation, not just the number of points. For the current proof, the concrete next target remains an actual marked prime-count asymptotic or a sufficient averaged error bound on one of the certified far-edge rectangles. No conjecture is claimed solved.
