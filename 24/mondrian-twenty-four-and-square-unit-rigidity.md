# 24: Mondrian counts, group orders, and exact transfers

## An exact 24-tile certificate, and an aspect-ratio census

Independently checked the [24 integer coordinate rows](https://github.com/FreemanSlaughter/perfect-mondrian-rectangle/blob/1560b50294a73f1dab4d3aaaf141dafbf181c64a/construction/rectangular24_coordinates.csv): all have area 8,870,400, all unordered side pairs differ, there are no squares, and each of the 13×12 elementary grid cells is covered exactly once. The displayed canvas is 16,128×13,200. The [upstream-exclusion summary](https://github.com/FreemanSlaughter/perfect-mondrian-rectangle/blob/1560b50294a73f1dab4d3aaaf141dafbf181c64a/minimality/README.md) attributes minimality amongst nontrivial perfect partitions to a graph reduction and computer-assisted enumeration through 23; that classification was not rerun here, and is not the Lean construction theorem.

Divide the y-coordinate by 2 to get primitive sides `(w_i,h_i)` on a 16,128×6,600 canvas. The gcd of each coordinate list is 1, so affine rescalings that stay integral have positive integer scale factors a,b. Put r=a/b. Equal-area makes widths pairwise distinct, so the only way to create a square or duplicate shape is rotation. For every i≤j the unique forbidden ratio is

    r = h_j/w_i = h_i/w_j.

The diagonal tests squares. Reduce each rational ratio and count its marked pairs. Exactly **262** ratios are forbidden: 228 have one marked pair, 30 have two, and four have three. The four triple ratios are 4:7, 12:35, 3:7, 11:28. At scale product ab=24, exactly **six of eight** ordered factor pairs remain legal. The two bad pairs are (4,6), which creates collisions 6~13 and 15~18, and (6,4), which creates 10~15. The displayed rectangle uses (1,2), while (2,1) makes tile 4 congruent to tile 14. The unique primitive square scaling is (275,672); it is **not** on the forbidden list, so the same exact pattern also gives a strict 24-tile square of side 4,435,200. The 39- and 42-tile pictures show other witnesses, not a larger minimum for square canvases.

## The seam graph is rigid even before the arithmetic search

Use the source's [two-terminal seam construction](https://github.com/platers/mondrian-problem/blob/9d2c7c69972b861fa1f1e8fc67d01ccae348d052/perfect/layouts/Layouts.md). Each connected horizontal seam is a vertex. Each tile gives an edge oriented to increasing y. With terminal potentials fixed at 0,H and tile area A fixed, the equations are the critical-point equations of
`Phi(y) = A Σ_e log(y_head − y_tail)`.
Its negative Hessian is the Dirichlet conductance Laplacian with `c_e=A/(Δy_e)^2=w_e/h_e`. The quadratic form is a sum of positive weighted squared differences and is positive definite on interior variations because the graph is connected and terminals are fixed. The feasible orientation chamber is convex. Thus there is **at most one** solution in each specified orientation, not necessarily a rational solution or a solution at all. A directed terminal-preserving automorphism would preserve each edge height; distinct heights force the automorphism to fix every edge and hence every vertex. This is an orientation-sensitive obstruction, not a claim about all unmarked graph symmetries.

For the displayed coordinates, the horizontal graph has 13 vertices and the vertical graph has 14, each with 24 edges. Unit-weight counts by exact Laplacian minors are
- Horizontal: 161,215 spanning trees, 135,135 spanning two-forests separating the terminals.
- Vertical: 135,135 spanning trees, 161,215 terminal-separating spanning two-forests.

Add the terminal edge in the exterior to get plane duals; its addition gives the Euler identity 13+14=24+3. Complementing a tree in the augmented graph exchanges an ordinary tree and a terminal-separating two-forest. At reciprocal conductances this gives `τ_y=(∏c_e)F_x` and `F_y=(∏c_e)τ_x`. The ratio `τ_y/F_y=W/H=336/275` follows independently because the potential y drives net current W at voltage H. Since there are an even number of equal-area tiles, `∏c_e = (∏w_e/A^12)^2` here; this square-class cancellation holds for any even number of tiles, not only 24.

Archive transfers: [cut versus cycle](https://github.com/eliottcassidy2000/math/blob/cbb51e9e815d6635bcf4713171753caaec0b5353/04-computation/bass_cut_cycle_ramanujan_klein.py) leads to the two different Laplacian minors, not an Ihara claim; [terminal-endpoint/gcd bookkeeping](https://github.com/eliottcassidy2000/math/blob/cbb51e9e815d6635bcf4713171753caaec0b5353/01-canon/theorems/THM-1283-terminal-endpoint-transfer-and-gcd-tax.md) suggests primitive-axis normalization before detecting a collision rather than trusting scale product; [positive atomic Appell moments](https://github.com/eliottcassidy2000/math/blob/cbb51e9e815d6635bcf4713171753caaec0b5353/04-computation/appell_atomic_counterexample_thm3021.py) supply a contrast: positive coefficients alone do not imply a root argument, whereas the connected Dirichlet sum of squares gives the required strictness here.

## Which 24s really share a cause?

- **Symmetry and finite geometry.** S₄ (order 4!) acts as the full tetrahedral symmetry group and as the cube rotation group, in the latter case by permuting its four body diagonals. The binary tetrahedral group is a different order-24 group: the unit-quaternion lift of tetrahedron rotations A₄. Its 24 unit quaternions (8 signed coordinate units and 16 all-sign half-integral units) are the vertices of a regular 24-cell, similar to the 24 roots ±eᵢ±eⱼ of D₄. This counts vertices, not the symmetries of the 24-cell. The binary tetrahedral group is SL₂(F₃), whose order is also 8×3 by choosing the first column nonzero and the second with determinant 1 (equivalently, the number of symplectic bases of E[3] once the pairing generator is fixed, in characteristic ≠3). S₄ and SL₂(F₃) are not isomorphic; their centers differ.
- **Multiplication tables.** Every unit modulo m squares to 1 iff m divides 24. CRT reduces to prime powers: odd primes must be at most 3 since x²−1 has at most two roots in a field; 2 mod 9 and 3 mod 16 block any larger local powers; the factors 3 and 8 both work. Equivalently `24 = gcd{p²−1 : p prime, p>3}`, with p=5,7 certifying sharpness. The unit group at 24 is C₂³, not either order-24 group.
- **Coding, packing and modular forms.** The extended Golay code has length 24 and M₂₄ acts on those coordinates. The [Leech–Sloane construction](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/6187C0A96E44CDF6BBDCD2DF41F615BC/S0008414X00053724a.pdf/sphere-packings-and-error-correcting-codes.pdf#page=13) connects that length to the 24-dimensional Leech lattice, which gives the [optimal packing](https://annals.math.princeton.edu/2017/185-3/p08). Its theta series has weight 12, no q term, and equals E₄³−720Δ. Here Δ=η²⁴; the exponent 24 clears the 1/24 shift in η and gives weight 12. This is a specific modular bridge, not an explanation for the Mondrian threshold. The T shift has exact order 24 on η; it is not a scalar character of all SL₂(Z).
- **Algebraic geometry and topology.** A complex K3 has Euler number 24 by Noether's formula: c₁²=0 and χ(O)=2, so c₂=12χ(O). An elliptic K3 with only nodal singular fibers therefore has 24 such fibers, not 24 singular fibers in every fibration. See [Huybrechts's lectures](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). Riemann–Roch also brings in the number 24 as the reciprocal of the coefficient in `td₃ = c₁c₂/24`; this is a genus formula, not a tiling count.
- **Additive arithmetic.** The direct sum-of-squares identity is `1²+…+24²=70²`. Also σ(14)=σ(15)=σ(23)=24; these are individual divisor-sum statements, not mechanisms for the tile dissection.

## Short exact replay

```python
import csv, sys
from fractions import Fraction as F
from collections import Counter
T=[tuple(map(int,(r[k] for k in ('x','y','width','height'))))
   for r in csv.DictReader(open(sys.argv[1]))]
x=sorted({z for a,b,w,h in T for z in (a,a+w)})
y=sorted({z for a,b,w,h in T for z in (b,b+h)})
assert (x[0],x[-1],y[0],y[-1])==(0,16128,0,13200)
assert len(T)==24 and all(w*h==8870400 and w!=h for a,b,w,h in T)
assert all(sum(a<=l<r<=a+w and b<=s<t<=b+h for a,b,w,h in T)==1
           for l,r in zip(x,x[1:]) for s,t in zip(y,y[1:]))
assert len({tuple(sorted((w,h))) for a,b,w,h in T})==24
R=Counter(F(hj//2,wi) for i,(_,_,wi,hi) in enumerate(T)
          for _,_,wj,hj in T[i:])
assert Counter(R.values())=={1:228,2:30,3:4}
assert [a for a in range(1,25) if 24%a==0 and F(a,24//a) in R]==[4,6]
assert F(275,672) not in R
```

Ordered two-terminal graph edge lists (tile-ID order; first and last vertices are terminals), to independently replay the two deleted-row-and-column Laplacian determinants:

    horizontal [[0,10],[0,6],[0,1],[1,6],[1,2],[2,6],[2,3],[3,6],[3,4],[3,7],[4,5],[4,7],[5,6],[5,9],[6,10],[6,8],[6,11],[7,9],[8,10],[8,12],[8,11],[9,11],[10,12],[11,12]]
    vertical   [[0,1],[1,2],[2,13],[2,4],[4,13],[4,5],[5,13],[5,7],[7,12],[12,13],[7,11],[11,12],[7,10],[10,11],[1,3],[3,9],[9,10],[11,13],[3,6],[6,8],[8,9],[10,13],[0,6],[8,13]]
