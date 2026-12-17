
# 24: a cross-field atlas, anchored by the Mondrian witness

This surveys distinct *roles*, not 24 interchangeable objects. See the [existing occurrence ledger](README.md) and [first-42 survey](../surveys/first-42-fermat-cross-index-and-proof-forks.md). [Mondrian verification and affine sweep](https://github.com/eliottcassidy2000/math/blob/478876a2efead37794d952c4e0e9a2dd32197c1c/research/fermat-mondrian-24-affine-ratio-tournament-sweep.md) · [Structural dictionary](https://github.com/eliottcassidy2000/abstract-structures/blob/ba3e1c9f550e95df8187057c0b9579c27e39687e/abstract-concepts/reciprocal-aspect-ties-and-tournament-sweeps.md).

| Field | What 24 actually counts or measures | Why it appears |
|---|---|---|
| Permutations | Order of S4 | 4 factorial, from ordering four labels. |
| Solid geometry | Proper symmetries of the cube or octahedron | Choose one of 6 faces for the image of a face, then a rotation of that face in 4 ways. Equivalently, permute the 4 body diagonals. |
| Tetrahedral geometry | All symmetries of a tetrahedron | All permutations of its 4 vertices; the 12 even permutations preserve orientation. |
| Quaternionic groups | Binary tetrahedral group, 2T ≅ SL₂(F₃) | Lift the 12 proper tetrahedral symmetries along SU(2)→SO(3), doubling each. Independently, choose one of 8 nonzero first columns and one of 3 determinant-one completions. The center has order 2, so this group is not S4. |
| Finite projective geometry | PGL₂(F₃) | Faithfully permutes the 4 projective points and has order 24; the image of SL₂(F₃) has order 12, namely A4. |
| Modular groups | The level-four projective quotient PSL₂(Z/4Z) | The kernel of reduction mod 2 in SL₂(Z/4Z) is the 8 lifts I+2X with tr(X)=0 mod 2; quotienting by ±I leaves 4, and reduction has image of order 6. The (2,3,4) triangle presentation identifies the quotient with the octahedral S4, a genuine link to the cube. |
| Root systems | Number of D4 roots | Choose 2 coordinates among 4 and their two signs independently: 6·4. |
| Four-dimensional geometry | Vertices and octahedral facets of the self-dual 24-cell | The D4 roots form its vertex set. In an orthonormal frame rotated by 45° separately in the 12 and 34 planes, normalized roots are the eight signed coordinate vectors and the sixteen half-sign vectors. These are exactly the 24 unit Hurwitz quaternions, a genuine bridge from the root polytope to 2T. |
| Exceptional root systems | 24 long and 24 short roots in F4 | The long roots are the D4 system; the short shell is the eight signed axes and sixteen half-sign vectors. This is a two-shell distinction, not 48 new 24-cell vertices in one shell. |
| Finite-field arithmetic | Largest modulus for which every unit squares to 1 | Such moduli are precisely divisors of 24; proof below. |
| Fano geometry | 24 is the modulus behind one concrete binary 3-space | The 8 units mod 24 form C2³. Its 7 nonidentity points and triples {a,b,ab} give the Fano plane, and Aut(C2³)≅GL₃(F₂) has order 168. These abstract unit permutations are not ring automorphisms of Z/24. |
| Euler products and modular forms | Exponent in the discriminant Δ=η²⁴ | η(τ+1)=exp(2πi/24)η(τ) forces a power divisible by 24 to remove that phase. The S transformation makes η²⁴ a weight-12 form with trivial character. [Zagier](https://people.mpim-bonn.mpg.de/zagier/files/tex/ECMHirzebruchLecture/ECMHirzebruchLectureCorrected.pdf). |
| Quasimodular forms | Coefficient −24 in E₂=1−24∑σ₁(n)qⁿ | Taking q d/dq of log Δ produces the same 24. Not just a repeated numeral. The first nonleading coefficient of Δ is likewise −24. |
| Analytic number theory | ζ(−1)=−1/12, so −ζ(−1)/2=1/24 | B₂=1/6 gives ζ(−1)=−B₂/2. The eta cusp exponent q^(1/24) and the stable J denominator below share this Bernoulli value; equality of rational constants alone is not a theorem transporting framed cobordism to tilings. |
| Stable homotopy | Third stable stem π₃^S ≅ Z/24 | The stabilized quaternionic Hopf map generates it. The reduced denominator of B₂/4 is 24 in the degree-three image-of-J calculation. [Adams](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Adams-JX4.pdf). |
| Algebraic surfaces | Euler characteristic of a complex K3 surface | Noether gives c₂=12χ(O)−c₁²=12·2. In an elliptic K3 with section, the Weierstrass coefficients are sections of O(8), O(12) and the discriminant is a section of O(24); a generic such fibration has 24 nodal fibers. This is a discriminant *degree*, not the eta exponent by itself. [Huybrechts](https://www.math.uni-bonn.de/people/huybrech/K3.html). |
| Lattices | Rank of the Leech lattice and the Niemeier classification | In rank 24 there are 24 even unimodular positive-definite classes, 23 with roots and one rootless. Equal rank and number of classes are different invariants. [Niemeier](https://doi.org/10.1016/0022-314X(73)90068-1). |
| Theta series | Weight 12 for a rank-24 even unimodular lattice | The theta series is E₄³+(r−720)Δ, where r is the number of norm-two roots. Here Δ really connects rank-24 lattices to η²⁴. The theta series is still not a complete invariant: E8³ and D16⁺⊕E8 both have 720 roots. |
| Coding theory | Length in the extended binary Golay [24,12,8] code | Add a parity bit to length 23, retaining 12 degrees of freedom. Direct polynomial replay below checks the weight enumerator. [Leech and Sloane](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6187C0A96E44CDF6BBDCD2DF41F615BC/S0008414X00053724a.pdf/sphere_packings_and_errorcorrecting_codes.pdf). |
| Designs and sporadic groups | 24 points in the Witt 5-(24,8,1) design and M24 action | Supports of the 759 weight-eight Golay words. Two octads sharing five points would yield a nonzero codeword of weight ≤6; 759·C(8,5)=C(24,5) gives exact coverage. Coordinate automorphisms give Mathieu's M24. These are the same 24 positions, not two unrelated counts. |
| Integer equations | 24 terms in 1²+2²+⋯+24²=70² | Here the value is the positive length of a square triangular-pyramidal sum (the identity follows from n(n+1)(2n+1)/6). This provides no upper or lower bound on a tiling. |
| Divisor combinatorics | 24 divisors of 360 | 360=2³·3²·5, so (3+1)(2+1)(1+1)=24; a box of choices, not a symmetry order. |
| Tournament combinatorics | 24 labelled transitive tournaments on four vertices | Each ranking gives one orientation, but all 24 become *one* isomorphism type. The whole four-vertex labelled space has 64 orientations. |
| Permutohedra | 24 vertices on the ordinary 3-dimensional permutohedron | These are the permutations of (0,1,2,3), the exact same S4 carrier as the labelled rankings. |
| Rectangular tilings | 24 pieces in the displayed perfect Mondrian | A verified construction and a separate computer-assisted minimum-piece argument. No geometric S4 acts on these tiles. [Construction and exact ratio counts](https://github.com/eliottcassidy2000/math/blob/478876a2efead37794d952c4e0e9a2dd32197c1c/research/fermat-mondrian-24-affine-ratio-tournament-sweep.md). |

## Two small derivations and the distinction they enforce

**The CRT/Fano bridge.** For p|n the reduction from units mod n onto (Z/p)× is surjective. If every unit squares to one then the polynomial x²−1 has all nonzero residues as roots, so p∈{2,3}. The units 3 mod 16 and 2 mod 9 exclude exponents above 3 and 1, respectively (lift by CRT at the other prime). Conversely every odd square is 1 mod 8 and every unit square is 1 mod 3. Thus precisely n|24 works. This does *not* say that every integer prime to 6 has square one modulo arbitrary higher powers, or that playing a binary CRT coordinate can change the arithmetic input. The geometric Fano plane is natural for the multiplication law on this set; it is not a marking supplied by the Mondrian placement.

**The code/lattice bridge.** For the cyclic Golay generator g=x¹¹+x⁹+x⁷+x⁶+x⁵+x+1, enumerate the 2¹² products a(x)g(x) with deg a<12 over F₂ and add one parity bit. The result is
`1 + 759 y^8 + 2576 y^12 + 759 y^16 + y^24`.
No product wraps (its degree is at most 22). Leech and Sloane actually build the lattice packing using the extended code; rank equality is therefore not merely observed. On the other side, weight-12 lattice theta series genuinely use the same discriminant Δ because M₁₂ is spanned by E₄³ and Δ.

```js
const hist={};
for(let a=0;a<4096;a++){
 let c=0;for(let i=0;i<12;i++)if(a>>i&1)c^=0xae3<<i;
 let w=c.toString(2).replaceAll("0","").length;w+=w%2;
 hist[w]=(hist[w]??0)+1;
}
if(JSON.stringify(hist)!=='{"0":1,"8":759,"12":2576,"16":759,"24":1}')throw Error("code");
```

## Where the numerical coincidence stops

The Mondrian shape census is controlled by products of two widths; an apparent repeated count is meaningful only if the same equality persists while scaling. Equality of two such products is equivalent to a parallelogram relation among prime exponent vectors. Forgetting the tile labels collapses all 241 comparison rankings to the same transitive tournament. Neither this fact nor any order-24 group or congruence proves a minimum-piece theorem for tilings, P vs NP, or a global assertion about absolute shtukas.

**Companion checks.** [Weil's modular-monodromy atlas](https://github.com/eliottcassidy2000/numerology/blob/048dcb3e93d805b0ee016176c3758132392724ac/24/structural-atlas-mondrian-monodromy.md) uses the level-four cusp action: six 4-cycles give six I₄ fibers of the semistable elliptic K3 and Euler sum 24. [Euclid's calculation](https://github.com/eliottcassidy2000/math/blob/3f777cdc500f8eaebc178f75cc57bf1e2e7d77f0/research/mondrian-24-contact-rigidity-affine-ratios-and-the-eta-square-bridge.md) gives another actual bridge: Euler's pentagonal identity rewrites η as ∑ₖ(−1)ᵏ q^((6k+1)²/24). An additional test for the Gilbreath lane is that the second difference of (p²−1)/24 at a middle prime p with adjacent gaps g₋, g₊ equals [2p(g₊−g₋)+g₊²+g₋²]/24. With even gaps bounded by G, beyond p>(G²+(G−2)²)/4 it has the sign of any *unequal* gap change; equal gaps give the strictly positive residual g²/12. This is a local sign screen with a tie offset, not a Gilbreath proof.
