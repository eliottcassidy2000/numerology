# Beal §7.6: three marked primes are the division support of one point

This supplements the [section-by-section ledger](https://github.com/eliottcassidy2000/numerology/blob/8fa4e22463ba43de8d3507dc6ef9472a6911d35f/beal-order-three-equation-ledger.md). Source: [Beal's conjecture and primes of order three, §7.6](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf). This is an independent calculation about the example, not a verification of the spectral-height theorem.

## Why 73, 271 and 919 occur together

On E: Y²=X³−34992 the paper uses Q=(73,595), x=(Y+324)/(6X), y=(Y−324)/(6X). These give x³−y³=9 and the primitive clearing at Q is (A,B,H)=(919,271,438) for A³=B³+9H³. The cubic division polynomial factors on E:
    
    ψ₃(X)=3X(X³−139968)=3X(Y−324)(Y+324).
    ψ₃(Q)=3·73·271·919.

All three marked primes are good and distinct, the other factors and 2Y are units at each, and Q modulo each has exact order 3: it is a finite point and ψ₃ vanishes. So the three primes are not just unrelated factors of three output integers. They are the three good primes where this particular point reduces into 3-torsion, distinguished by *which factor* vanishes.

## Exact valuation law (conditional on the multiplier, not a heuristic)

For a positive multiplier m≡1 (mod 6) with [m]Q in the positive real chart, write its primitive clearing as (A_m,B_m,H_m). Then
    
    v₂(H_m)=v₃(H_m)=1,
    v₇₃(H_m)=1+v₇₃(m),
    v₂₇₁(B_m)=1+v₂₇₁(m),
    v₉₁₉(A_m)=1+v₉₁₉(m).

At each good marked prime p, the nonzero reduction has a unique local 3-torsion lift T; multiplication by 3 is invertible on the formal kernel, so one can obtain T by subtracting the unique formal-kernel solution of [3]U=[3]Q. Doubling gives X(2Q)−X(Q)=−ψ₃(Q)/(4·595²), of valuation 1. Since 2Q≡−Q, the numerator of the addition slope for 2Q+Q is a unit. Thus X(3Q) has valuation −2 and the formal parameter of 3Q has valuation 1. The parameter of [m](Q−T) has valuation 1+v_p(m) by the formal logarithm isometry at odd p>3. Since [m]T=T, this is precisely the distance to T at [m]Q. At 73 the function X vanishes simply at T; at 271 and 919 the functions Y−324 and Y+324 respectively vanish simply, since dY/dX=3X²/(2Y) is a unit there. The other coordinate factors are units. Clearing x and y therefore records the valuations displayed above.

At 2 and 3 the reduced cubic is cuspidal, and Q reduces to the nonsingular point (1,1) in its additive smooth locus. Since m≡1 (mod 6), [m]Q has the same reduction; the two numerators and X are units at these primes, leaving the single factor from 6. For primitive clearing, take the least common denominator H. A common prime of both numerators is impossible: by A³−B³=9H³ it would have to be 3 (as it cannot divide H), and then the two sides would have incompatible valuations (at least 3 versus 2).

Thus the five valuations from the example are preserved exactly on the multiplier classes coprime to 73·271·919 within m≡1 (mod 6). The relative density of these arithmetic classes is 17,845,920/18,180,577 ≈ 98.1593%; this percentage concerns the local conditions, not positivity. The progression m≡1 (mod 109083462) alone preserves them. The real curve is connected, and an infinite-order point has dense multiples on its real circle, including on this progression. One can see that Q is nontorsion directly from the formal parameter of 3Q at 73. Hence infinitely many points in this explicit progression return to the positive arc around Q.

The organizing principle is to inspect the divisor of the map being read *before* multiplying or comparing the separate coordinate marks. Returning to the same finite-field point (a coarse return) does not preserve the valuations: the multiplier must also avoid these three finer prime-power directions.
