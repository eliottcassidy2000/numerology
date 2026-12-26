# 125 and 64: exact higher-weight Frobenius escape at a Mersenne denominator

[Normalized all-weight rigidity and positive-characteristic construction](https://github.com/eliottcassidy2000/each-problem/commit/a9924cc017d76f59204f436e12909501141d42f0). In characteristic zero the normalized z-affine family with reversed weights (−1,1,m) has solutions only for m=2. In odd characteristic p≥5, the higher-weight construction instead works whenever m>2, m≡2 mod p, with separable generic degree 2m−1 and m+1 distinct geometric axis points.

Take the scalar-grid Mersenne denominator m=2^r−1, r≥3. Every prime factor p of 2^r−3 is at least5, so this gives a literal mathematical family at every such r. The first entries (r,m,smallest permitted p,generic degree,axis points):
3 | 7 | 5 | 13 | 8
4 | 15 | 13 | 29 | 16
5 | 31 | 29 | 61 | 32
6 | 63 | 61 | 125 | 64
7 | 127 | 5 | 253 | 128
8 | 255 | 11 | 509 | 256
9 | 511 | 509 | 1021 | 512
10 | 1023 | 1021 | 2045 | 1024
11 | 2047 | 5 | 4093 | 2048
12 | 4095 | 4093 | 8189 | 4096

At r=6, m=63, p=61; 2m−1=125=5³ and m+1=64=4³. This is a genuine weight-to-fiber-degree relation, not a claim about a neural-network quantizer. Conversely degree 27=3³ does *not* occur in this particular positive-characteristic ladder: it would require m=14, hence p|12, excluded by p≥5. This is a restricted 27/125 separation, not the Pollock, Moore, or Fermat cutoff. The [old pentagonal pair-cover census](https://github.com/eliottcassidy2000/each-problem/commit/d36f32391fae7163f05cb475cd377d0bf6bae412) also produced 125 covers in a wholly different group-action problem. Equal counts are not equivalence or causality.
