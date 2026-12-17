# The Mondrian 24, and other mathematical 24s

## Exact audit of the rectangle

[Freeman Slaughter's source](https://github.com/FreemanSlaughter/perfect-mondrian-rectangle) adapts the [upstream planar pattern](https://github.com/platers/mondrian-problem/tree/9d2c7c69972b861fa1f1e8fc67d01ccae348d052). The published **16,128 × 13,200** integer canvas has 24 pairwise noncongruent nonsquare rectangles of area **8,870,400**. Reading the [24 coordinate rows](https://github.com/FreemanSlaughter/perfect-mondrian-rectangle/blob/main/construction/rectangular24_coordinates.csv) gives 276 disjoint pairs, all areas equal, and total tile area equal to the bounding rectangle. Together with containment this proves coverage. Its Lean theorem verifies the witness, not the global minimum. The [upstream exclusion through 23](https://github.com/FreemanSlaughter/perfect-mondrian-rectangle/blob/main/minimality/README.md) is computer-assisted. The 39- and 42-piece images in the discussion are separate square witnesses, not minimum claims. Indeed the upstream pattern for this 24-piece result itself has an integer square realization, of side 4,435,200.

### A second exact 24 on the same pattern

Use the primitive affine grid, 16,128 × 6,600, with tile area A=4,435,200. Let the x multiplier be m and the y multiplier n. Axis coordinates in the primitive grid each have gcd 1, so positive rescalings giving integer coordinates, after translation of the origin, have m,n positive integers. All widths w_i are distinct. Tiles i,j become congruent **after rotation** iff n/m=w_i w_j/A. For any fixed ratio the collisions form a matching, since a width has at most one partner (the reciprocal involution w↦(n/m)A/w). One must also exclude square tiles, corresponding to the same equation with i=j.

Require the longer side to be at most 1.10 times the shorter. Then the exact bounds are `(672/275)·(10/11) ≤ n/m ≤ (672/275)·(11/10)`. For mn<24, m≤3; m=1 has no integer n, m=2 gives n=5, and m=3 gives n=7. Ratio 5/2 collides on tiles 11 and 15; 7/3 collides on 10/16, 11/20, and 12/23. The first admissible pair is therefore **(m,n)=(3,8)**, with product **24** and canvas **48,384 × 52,800**. It has no pair collision and no square tile by the exact width-product test. This is optimal only within the specified affine pattern and the 10% window. In fact the minimum scale product is 24 throughout the exact aspect-cap interval **[275/252, 336/275)**. Below the upper endpoint an eligible ratio satisfies 2<n/m<3. For product below 24 this leaves only the same two blocked ratios; at the upper endpoint the allowed pair (1,2) takes over, and at the lower endpoint (3,8) first enters. The two 24s describe different invariants; no theorem equates them. This is a finite counterpart to the archive's [marked aspect-window problem on the 42-tile pattern](https://github.com/eliottcassidy2000/abstract-structures/blob/main/abstract-concepts/mondrian-marked-aspect-window-and-balanced-divisors.md).

For a fixed proper rectangle, any symmetry of a perfect tiling must fix every tile, since shapes are distinct. A half-turn would force all tile centers to coincide. An axis reflection would force every tile to straddle its axis; their projections along the axis would have disjoint interiors, so almost every perpendicular cross-section would have a single full-width tile. Equal areas would then make all tiles congruent. On a square, diagonal reflections or quarter turns also force fixed axis-aligned tiles to be squares. Thus in this class with more than one tile the tiling has **trivial** geometric symmetry, including on a square. Labeling the tiles by a group of order 24 cannot make that action a symmetry of the tiling.

## Mechanism map

| 24 counts | Branch | What forces it |
|---|---|---|
| 4! | Combinatorics, group theory | Orders of four marks, chambers of the braid arrangement A3, and the 24 monomials of a generic 4×4 determinant before collecting. The 24 relabelings of a transitive tournament on four vertices are exactly these four-mark orders, not its automorphisms. |
| 24 proper cube rotations | Geometry, group theory | The action on the four body diagonals is faithful and identifies the rotations with S4. Their sign-even subgroup gives the 12 tetrahedral rotations. |
| 24 elements of the binary tetrahedral group | Lie groups, quaternions | The preimage of the 12 tetrahedral rotations under Spin(3)→SO(3) has 24 elements. It is SL(2,F3), not S4. In quaternion coordinates these are the eight signed coordinate units and sixteen half-coordinate units. |
| 24 vertices of the 24-cell | Polytopes, lattices | Those same 24 unit quaternions are a vertex model of the regular 24-cell. Equivalently, a rotation and rescaling gives the D4 roots ±e_i±e_j, counted by 4·C(4,2). This is a direct geometric bridge to the binary tetrahedral group. [Musin proved the optimal four-dimensional kissing number is 24](https://annals.math.princeton.edu/2008/168-1/p01). |
| 24 symmetries in PGL(2,F3), 24 in SL(2,F3) | Finite geometry | PGL acts faithfully and sharply 3-transitively on the four points of P¹(F3), giving S4. SL instead fixes determinant and has the central ±I: its projective image is A4. This separates a projective four-point or frieze chart from its lift. |
| 24 vertices on the three-dimensional permutohedron | Coxeter combinatorics | The permutations of a generic four-coordinate vector in the A3 chamber give the truncated octahedron. This is not the four-dimensional 24-cell. |
| 24 as universal square-minus-one divisor | Elementary number theory | If gcd(a,6)=1 then a²−1 is divisible by 8 (consecutive even neighbors) and by 3. Sharpness is a=5, where a²−1=24. Equivalently (Z/24)× is elementary abelian of rank 3 and 24 is the largest modulus whose units all square to 1: for any such modulus each odd prime power divides 3, and its 2-part divides 8. |
| 24th power of eta | Modular forms | The T multiplier is exp(2πi/24); Δ=η²⁴ begins with q and has weight 12. The constant −1/12 in the zeta-regularized sum gives −ζ(−1)/2=1/24, the same exponent in the regularized oscillator-product expression for eta. [Eta transformations](https://dlmf.nist.gov/23.18). |
| 24 in elliptic K3 | Algebraic geometry, topology | c₂ integrates to 24: Noether's formula gives 12χ(O_K3)=24 since K is trivial and χ(O)=2. In a generic elliptic K3 with section, this is also the 24 simple zeros of the Weierstrass discriminant, a section of O(24), giving 24 nodal fibers. Here the shared mechanism with modular Δ is weight 12 applied to a degree-2 Hodge line, not an equality with every other 24. [Elliptic K3 family](https://arxiv.org/abs/1110.4266). |
| Length 24 in the extended binary Golay code | Coding and design theory | The extended [24,12,8] code's octads form S(5,8,24) with C(24,5)/C(8,5)=759 blocks. Automorphisms give M24, not a group of order 24. |
| Rank 24 and 24 classes | Lattice theory, packing | The rank-24 even unimodular lattices have 24 isometry classes, with the rootless Leech lattice one of them. Golay glue enters a construction of the Leech lattice, a structural code-to-lattice bridge. The dimension, number of classes, and kissing number are distinct: the Leech kissing number is 196,560. [Optimal packing in dimension 24](https://annals.math.princeton.edu/2017/185-3/p08). |
| 24 in the four-dimensional lattice theta series | Enumeration, modular forms | In standard integral coordinates the D4 shell of squared norm 2n has r₄(2n)=24∑_{d|n, d odd}d, from Jacobi's four-square theorem (the divisors of 2n not divisible by 4 are d and 2d for d odd). The first shell is the same 24-point geometry, not just another echo. |
| 24 in an arithmetic product graph | Square-sum / archive | In the positive square-sum graph, the two smallest neighbors of 24 are 1 and 12, since 25−24=1 and 36−24=12. This is the sum test, not the Mondrian reciprocal-product test. |

The aspect calculation only uses the published coordinate widths. A compact exact replay, with integer arithmetic:

```python
from csv import DictReader
from pathlib import Path
with Path("construction/rectangular24_coordinates.csv").open() as f:
    w = [int(r["width"]) for r in DictReader(f)]
A = 4435200
def conflicts(m,n):
    return [(i+1,j+1) for i,a in enumerate(w)
            for j in range(i,len(w)) if m*a*w[j] == n*A]
assert conflicts(2,5) == [(11,15)]
assert conflicts(3,7) == [(10,16),(11,20),(12,23)]
assert conflicts(3,8) == []
assert conflicts(275,672) == []
candidates = [(m*n,m,n) for m in range(1,25) for n in range(1,25//m+1)
              if m*n<=24 and
              10*max(672*m,275*n)<=11*min(672*m,275*n)
              and not conflicts(m,n)]
assert min(candidates) == (24,3,8)
```
