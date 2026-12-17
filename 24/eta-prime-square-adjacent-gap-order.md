# 24: the prime-root eta reindexing preserves a signed comparison

For primes p>3, p²≡1 mod24 and E(p)=(p²−1)/24 lies in the generalized pentagonal support of Euler's eta expansion. This is a structural use of 24: the exact affine denominator in the quadratic map. It is independent of the number of tiles in a perfect Mondrian partition, and the prime-root subset is not the full eta support.

[Proof and exact small-range replay](https://github.com/eliottcassidy2000/math/blob/65b19fe9f76dd06fcfaf9edb0ebf624edbe4a183/research/eta-prime-square-preserved-gap-order-through-64-bit.md): every adjacent *unequal* gap comparison for consecutive primes >3 below 2^64 survives under E, while an equal gap pair becomes increasing. The computation uses a published exhaustive maximum-gap bound and an independent small sieve. For example 47,53,59 has ordinary gaps 6,6, but E-gaps 25,28.

This does not commute with the Gilbreath difference operator or establish the leading-one conjecture. A separate [marked finite-depth decoder](https://github.com/eliottcassidy2000/math/blob/d3d9b340392cf9c7fdc7d5b268daee6952ccfed5/research/heraclitus_gilbreath_eta_binomial_curvature_and_even_decoder.md) recovers even difference rows under a scale inequality. See also the [structural atlas](./mondrian-and-the-structural-24s.md).
