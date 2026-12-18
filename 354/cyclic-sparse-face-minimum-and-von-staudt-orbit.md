# 354: minimal report order and a von Staudt transient

- **Cyclic sparse-face readout.** For excess exponents on 2, 3, 5, 7 with product at most 10,000, [Shannon's exhaustive search](https://github.com/eliottcassidy2000/math/blob/9d385c91202ec0a144d423f507f3f8fb1a96aa51/research/gilbreath-four-pin-product10000-exact-cyclic-and-kummer-minima.md) gives minimum abstract order 352 and minimum realizable single-auxiliary-prime order 354.
- **Independent dynamical occurrence.** Under the [archived von Staudt product map](https://github.com/eliottcassidy2000/math/commit/b5ae169b3be31792ab49eeebb6eb9876d2095ade), (V(n)=\prod_{p-1\mid n}p) over primes (p), the input 58 has image (2\cdot3\cdot59=354), then (V(354)=2\cdot3\cdot7=42), and (V(42)=1806=V(1806)). For 58 the possible (p-1) are 1, 2, 29, 58; for 354 they are 1, 2, 3, 6, 59, 118, 177, 354. Divisor enumeration proves these transitions exactly.

One role is the size of an output alphabet; the other is a transient integer in a divisor-driven orbit. The shared integer does not identify the two operations.
