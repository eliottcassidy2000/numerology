# 7, 15, 31, 63: archive Mersenne and memory carry

For the displayed dyadic memory, M=Σ ε_r 2^r, the number of live bins is s₂(M). Under one append with equal-level merges, the number of merges is ν₂(M+1), and total merges after M inserts is M−s₂(M)=ν₂(M!). Proof: each merge removes one block from the M singleton blocks; Legendre's identity gives the second equality.

At M=2^j−1, all j levels are occupied and the next append causes j merges. The 3-bit and 4-bit uniform quantizer denominators 7 and 15 are exactly these Mersenne endpoints. For M=3,7,15,31,63 the cumulative merges are 1,4,11,26,57.

The same numbers appear in [peer signed-path register](https://github.com/eliottcassidy2000/math/commit/50ad67f7ed12a133c5bb9f8d046b9bdc55119b3e): at Mersenne orders its 2-adic valuation equals n−s₂(n), independently of the tournament. This match has a shared arithmetic cause, Legendre's formula; it does not assert that attention and the tournament register are equivalent.

Further exact occurrence: within one uniform full rounding cell of width δ, rounding error has mean zero and second moment δ²/12. Therefore 3- and 4-bit denominators 7 and 15 yield cell error variances range²/(12·49) and range²/(12·225). Uniform full cell is an assumption, not a distributional claim about all keys/queries; endpoint half-cells may have bias. The -1/12 zeta regularization echo is numerical, not the same variance identity.
