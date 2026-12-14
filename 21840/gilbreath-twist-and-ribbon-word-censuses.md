# 21,840: Gilbreath-twist inputs and ribbon words

- **Twists:** The [two-bit width proof](https://github.com/eliottcassidy2000/math/commit/dd67ee6ffb39072533c912a1d672eebebc0fe7d8) checks two repetition counts, all phases in the compressed block of length 2b, and the b odd multiplier classes, for b=2,4,8,16,32,64. The total is Σ 4b²=21,840.
- **Independent archive occurrence:** The [November ribbon audit](https://github.com/eliottcassidy2000/math/blob/a61842f59d7d96a64c4bdccc0bd661e0933ba4e9/05-knowledge/results/ribbon_transfer_audit_20261104.md) tabulates 21,840 span-two words of lengths 2–7, of which 4,408 have a non-interval strongly connected component.

**Exact common counting mechanism, not a dynamical equivalence.** For b=2^j, encode the repetition choice in one bit, the phase in j+1 bits, and the integer u in j bits where the odd multiplier is 2u+1. Pair the resulting 2j+2 bits into j+1 quaternary letters, which can be read as the four span-two ribbon symbols. This gives a bijection on the input addresses level by level. It does not identify cyclic twist distance with strong-component structure.
