# 63: swap obstruction and a Pythagorean odd leg

[The marked Collatz diamond](https://github.com/eliottcassidy2000/math/blob/9a3c3f0b4785ad8627c305ba6dce8a405ce411fd/research/collatz-affine-diamond-exact-marked-modulus.md) obtains obstruction 63 from swapping halving exponents (1,7). [The older square-sum arithmetic-progression archive](https://github.com/eliottcassidy2000/math/blob/41127e2f7ad39a85c018a5267cc8f0ae619d5c44/05-knowledge/results/ap_square_pythagorean_20261019.md) uses the primitive triple (63,16,65) at its node R³, producing the square-sum progression (386,8450,16514).

## Exact common mechanism

For u=2^d (d≥1), Euclid's parameters (u,1) give the primitive triple (u²−1,2u,u²+1). The words (1,1+2d) and (1+2d,1) have common denominator 2^(2+2d) and common slope numerator 9. Their affine constants are 5 and 3+2^(1+2d). Half the discrepancy is u²−1, *exactly* the odd leg. The same dyadic squared difference produces both numbers; the square-sum progression itself is a separate construction.

A genuine common terminal with different odd starts exists iff 9 divides u²−1, equivalently d≡0 mod 3 because 4 has order 3 mod 9. Necessity: subtract the two affine formulas. Sufficiency: choose arbitrarily large odd y in the residue class 2^(2+2d)y≡5 mod 9. Both affine preimages are positive odd integers and their first and final values are odd under the specified exponents (the terminal congruence fixes the full parity cylinder). Their start difference has magnitude 2(u²−1)/9. Thus among these dyadic Euclid triples, the (63,16,65) row is the first allowing a genuine rearranged join, and the start difference is 14. Explicitly 483→725→17 and 469→11→17. This is a finite exact bridge, not a global descent claim.
