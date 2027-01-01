# 253: a ternary period and an area ratio

In the [prime-power trit classification](https://github.com/eliottcassidy2000/each-problem/commit/173d687e6f7f055105cc85cc7c931de539cc344b), putting a=2 gives 11·23=253 sign classes modulo 529. Independently, 3^253, 3^23, 3^11 have residues 1, 118, 461 modulo 529, respectively. So this is the exact odd order, unchanged by taking signs. It counts the choices of the lone monomer in a minimal trit tiling.

The [earlier runner-cell correction](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L2610-L2617) instead divides an exact area by a proposed upper bound. The ratio (185/100464)/(11/8736) is 370/253. It exceeds one, invalidating that bound; the denominator is not an order of a residue group in that proof.

Numerical coincidence only. The period counts residual choices; the denominator records an inequality failure.
