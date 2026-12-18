# The first 25 carry moduli: one marked line and its first nonsplit restriction

Complement to the [first-25 Farey/Rule 90 atlas](https://github.com/eliottcassidy2000/numerology/blob/ad625185ee630bee58e992165cc0922357c1e8d2/atlases/first-25-farey-parents-square-sums-rule90.md) and the [marked perspectives / Prüfer carry atlas](https://github.com/eliottcassidy2000/math/blob/7850aa17f6956bea33bf1ab95cace53e2a236c93/research/first-25-farey-perspectives-frobenius-prufer-carries.md). Here q is the original cyclic carry modulus, N is the cut, and the mark is the monomial X in the reduced group of Z[X]/(X^(N+1),(1+X)^q−1).

At each prime power p^a exactly dividing q, split the polynomial as the p^a relation times a factor with p-adic unit constant term q/p^a. That factor is a unit in the truncated ring, so the literal marked p-component map is the [same prime-power map](https://github.com/eliottcassidy2000/math/blob/532f5a5244ddc71bf8d2dc3bbc866a2905733b48/research/erdos-first-25-marked-carry-orders-and-skeletal-restrictions.md), not just an isomorphic group of the same size. Thus the global order of X at N=q is the product shown below. The first nonsplit restriction occurs at the smallest prime dividing q; the kernel has order q at every cut.

| modulus q, with N=q | first nonsplit cut | order of X |
|---:|---:|---:|
| 1 | none | 1 |
| 2 | 2 | 2^2 |
| 3 | 3 | 3^2 |
| 4 | 2 | 2^5 |
| 5 | 5 | 5^2 |
| 6 | 2 | 2^6 × 3^3 |
| 7 | 7 | 7^2 |
| 8 | 2 | 2^10 |
| 9 | 3 | 3^6 |
| 10 | 2 | 2^10 × 5^3 |
| 11 | 11 | 11^2 |
| 12 | 2 | 2^13 × 3^6 |
| 13 | 13 | 13^2 |
| 14 | 2 | 2^14 × 7^3 |
| 15 | 3 | 3^8 × 5^4 |
| 16 | 2 | 2^19 |
| 17 | 17 | 17^2 |
| 18 | 2 | 2^18 × 3^10 |
| 19 | 19 | 19^2 |
| 20 | 2 | 2^21 × 5^5 |
| 21 | 3 | 3^11 × 7^4 |
| 22 | 2 | 2^22 × 11^3 |
| 23 | 23 | 23^2 |
| 24 | 2 | 2^26 × 3^12 |
| 25 | 5 | 5^8 |

A second marked test comes from the [exact dyadic transition](https://github.com/eliottcassidy2000/math/blob/478dce2f3dce89ffbcac470870ef2a0f4b1ba6a1/research/erdos-absolute-shtuka-dyadic-skeletal-restriction-two-coefficient-carry.md): in the 10→9 chart the upper bit that vanishes modulo the new cut reappears downstairs as 1+X⁴ relative to the marked lower generator. At 18→17 it reappears as 1+X⁸. Each 4 or 8 is half of the relevant Eisenstein degree; neither is chosen by numerical coincidence.
