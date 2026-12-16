# Beal's conjecture and primes of order three: equation-number ledger

Source: [December 14 preprint, pinned](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf). This ledger checks the numerical mechanisms and proves a flag identity independently; it is not an independent audit of the imported absolute spectral-height theorem. The [release index](https://github.com/openai/math/blob/main/history.md) is separate from the local examination of the attachment.

## 2, 3, 6, 12: the geometry explains the small primes

The paper's factors x+y, ζx+ζ²y, ζ²x+ζy sum to zero by 1+ζ+ζ²=0 and multiply to x³+y³. The norm x²−xy+y² and (ζ−ζ²)²=−3 explain why 3 is the ramified exception to removing a common factor. On the covers, 6=3·2 and 12=3·4 come from the cube map followed by the square or fourth power. They are degrees, which give H/6 and H/12 in the mean height. The six roots U⁶=1 give two marked triangles U³=±1. On D each triangle exhausts a distinct fiber with index two at each vertex; on X both triangles belong to the same fiber of 12, and the other six units of degree come from two points of index three. Same flags, different incidence.

### Exact flag theorem: six evenly spaced lines, with arithmetic costs 1, 2, 3

Use the primitive flag rows in §3.2, in the two groups:
```
short: (0,1), (1,−1), (1,0)
long:  (2,−1), (1,1), (1,−2)
```
Write a row (x,y) as x+yω where ω=e^(πi/3). Its squared norm is x²+xy+y². The six projective lines lie π/6 apart, and the squared lengths are 1 and 3 alternately. The paper's determinant-one Gram scaling is 2/√3, so the primitive flag heights differ by exactly (log 3)/2.

More strongly the actual rational linear operation
```
  (x,y) ↦ (x−y,x+2y)
```
is multiplication by 1+ω. It has determinant 3, is a similarity with length multiplier √3, and swaps the short and long triangles projectively. Its square is multiplication by 3ω. In the original integer frame the second move is therefore rotation followed by a common factor 3, which is discarded upon reprimitivizing. This is the precise fractional counterpart of keeping a conjugate shift in the same marked frame before Smith reduction.

Taking the absolute determinant of the 15 pairs yields:
* 1 on 9 pairs (all 3 short–short pairs and 6 mixed pairs);
* 2 on the 3 mixed pairs that are perpendicular in this Gram metric;
* 3 on all 3 long–long pairs.

Consequently p=2 folds opposite perpendicular partners into three two-element fibers and uses all of P¹(F₂). At p=3 the long triangle becomes one fiber while the three short flags stay distinct; that uses all of P¹(F₃). For every p≥5 all six flags are distinct, and at p=5 they exhaust P¹(F₅). At p≥7 there are unused directions. This is a genuine pair-geometry link to the [archive's prime-seven tournament sheets](https://github.com/eliottcassidy2000/math/blob/d8acb84378af7d0fa725636b6ad2efb2476a7a0a/07-reflections/hopf-s6-triangle-family-conductor-clutch-and-crossfrontier-root-20260824.md), not a claim that these flag collisions alone prove the spectral local gains.

## 13/10, 3/2, 42, 55, 57, 65: what is a budget and what is intrinsic?

The profile integrals in §4 are exactly 2(1−1/2)+(1/2−1/5)=13/10 and 2(1−1/4)=3/2. These are choices of read schedule integrated against dz/z². At p≥5 there is no second frequency in either half-open profile at ratio p; p=2,3 allow shared-input readings. The incidence collision claim above is logically separate from this fact about the chosen schedule.

In §1.2 the three minimal sorted hyperbolic signatures are (2,3,7), (2,4,5), (3,3,4). The first gives the largest reciprocal sum, 41/42. At the paper's ε=1/42 the residual exponent is 1−1/42²=1763/1764. This 42 is a triangle signature denominator; the 42 in H<42 log 2 for three 4-full terms is a different constant from the optimized inequalities in §7.4. The choice .455 is a switch in the estimate, not a geometric threshold. The bounds 2^55, 2^57, 2^65 are rounded budgets, not optimal dimensions, so 57 does not supply a Moore-graph bridge.

The exponents in Theorem 1.2 come from exact rationals, not from factor-pattern guessing: β=(.10009−1/12)/(1/24)=.40216, so 3/β=37500/5027. For the full product the rate γ=4362877/5850000 gives 3/γ=17550000/4362877. The factor 3 occurs because the mark σ(T) counts exactly v_p(T)=3, with measure 3 log p. The omission of 2 and 3 from P(T) is a separate bounded bad-place treatment.

For the terminal Beal search, 57 = 3·19 explains the cube-base cutoff 2^19; the least-fourth-power constraint is b<2^(57/4), so b<2^15 is a safe rounded loop cap. The reported 271433350 pairs equal 23299·23300/2. The paper's two scans count arithmetic hits with both choices u+v and v−u, not distinct Diophantine solutions; their zero coprime hits carry the conclusion.

## 8, 9, 73, 271, 919, 438, and the cubic elliptic twist

The example has 919³−271³=9·438³ and 438=2·3·73, so the third term has exact exponents (3,5,3), excluding a perfect power by gcd(3,5)=1. The integers 919 and 271 are not arbitrary prime-search parameters: both are 595±324 in the elliptic chart, while 438=6·73. The twist constant is 34992=432·9², and the numerator offset is 324=36·9. In general the same substitution (Y±36d)/(6X) sends Y²=X³−432d² to x³−y³=d. Thus the two signed numerators encode common and opposed coordinates as in the marked gluing work. Their levels are preserved by recurrence near the *same* point in all five named completions, not by choosing independent witnesses. For the separate signed Catalan result, 9−8=1 is the square/cube point (u,v)=(2,3) on v²=u³+1. Clearing rational denominators couples the exponent clocks by lcm(i,j), not by their product.

## Repunit 12, 13, 53, and 121, 400, 343

N_n(x)=(xⁿ−1)/(x−1), with the composition N_(ab)(x)=N_a(x)N_b(x^a). At length 12, the split N_6(x)(x⁶+1) has gcd at most 2, and N_3(x) and N_4(x³) are coprime because the latter is 4 modulo the former and the former is odd. These are exact factorizations, unlike the numerical estimate which excludes n≥16 in one pass but treats 12–15 separately. For length 13, a prime divisor other than 13 has multiplicative order 13 for x unless x≡1 (which cannot give a divisor other than 13). Hence p≡1 modulo 26, and the smallest possible prime is 53. This is a genuine Zsigmondy-style order filter, but primitive occurrence does **not** imply valuation 1 or 2: the height estimate is doing work that primitive-divisor existence cannot do.

The coefficients 1/3, 2/9, 14/81, 35/243, 91/729 are binomial coefficients from (1−z)^(-1/3); the last is the first omitted coefficient of x⁴(1−1/x)^(-1/3). The exceptional address 57 mod 81 comes from inverting 14 in 14x+12≡0 mod 81; it is not the preceding 57-bit budget. The solved examples give N_5(3)=121=11², N_4(7)=400=20², N_3(18)=343=7³. The last is exactly 18²+18+1, a projective-plane-shaped count, but there is no standard plane of order 18 asserted by this identity. The paper's 29 is the external least-prime-factor cutoff on an unknown length, not an exceptional base or an order in the cubic twist.

## Where the unifying mechanism actually lies

The repeated operation is: keep one marked object, compare its several readings in the same frame, then spend only the local defect in an explicit global budget. Six flags alone do not determine the cover, one frequency alone does not determine what a second gains on its kernel, and a primitive prime alone does not determine its depth. Known proof inputs, the deductions above, and decorative archive overlaps should remain separate.
