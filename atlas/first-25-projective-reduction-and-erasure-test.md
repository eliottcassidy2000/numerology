# First 25: a projective reading test
This is an additional experiment on fourteen *explicitly named* rational boundary points, not an interpretation of the colored interior labels or a reconstruction of a particular Farey diagram. It connects the [first-42 atlas](https://github.com/eliottcassidy2000/numerology/blob/main/atlas/first-42-symmetry-fano-and-finite-pollock.md) projective and number-role threads with the earlier [canonical small-number index](https://github.com/eliottcassidy2000/math/blob/main/05-knowledge/results/natural_number_roles_20261004.md).

Use the separately marked frame
```
∞, 6, 4, 3, 2, 3/2, 1, 0, -1/3, -1/2, -2/3, -1, -2, -5/2
```
and ask which named point was sent, from its reduction in P¹(Z/n). Count a collision per unordered pair. The ambient size is Dedekind's ψ(n)=n∏_{p|n}(1+1/p): over p^a the affine chart has p^a elements and the remaining chart has p^(a−1); multiply by CRT. Treat modulus 1 as the single-symbol observer.

| n | Ambient size | Colliding pairs | Role from the earlier atlas |
|---:|---:|---:|---|
| 1 | 1 | 91 | Unit; triangular, tetrahedral, square and octahedral start together; first Catalan number (triangle). |
| 2 | 3 | 27 | Binary valuation and Rule 90 XOR; 2 is the only even prime. The sign fold z↔−z is a two-element pairing away from zero in odd modulus. |
| 3 | 4 | 18 | Triangle / first Fermat prime / Collatz odd multiplier. The 2,3,r triangle-group excess changes sign at r=6. |
| 4 | 6 | 12 | Tetrahedron vertices; four unlabeled 4-tournaments; four directions in P¹(F₃). |
| 5 | 6 | 11 | 2,3,5 spherical case; golden discriminant; degree of extremal quintic unsolvability uses S₅; five is the tetrahedral Pollock target. |
| 6 | 12 | 2 | 2,3,6 Euclidean case; six tetrahedron edges; the octahedron is the line graph of K₄. Also F₆₄ has binary dimension six. |
| 7 | 8 | 6 | 2,3,7 hyperbolic case; Fano points; Paley(7); first nontrivial odd-index Mersenne prime 2³−1. The Fano flag and Paley-arc action is proved below. |
| 8 | 12 | 5 | 2³ elements of F₈, with 7 nonzero elements. Eight is also the sharp clean budget in two different quartic query directions, with different hidden inputs. |
| 9 | 12 | 3 | 3²: 2 has order 6 modulo 9; 2⁹≡−1 mod19, so the half-clock at 19 also has length 9. The primitive ninth cyclotomic factor is x⁶+x³+1. |
| 10 | 18 | 2 | T₄ and the ten edges of K₅; the Petersen loses five matching edges when contracted to K₅ along five spokes. The contraction retains rank-six integral circulation. |
| 11 | 12 | 4 | Lucas L₅=11; the known negative Collatz −17 cycle uses eleven halvings when odd affine steps are separated. |
| 12 | 24 | 0 | 12 unlabeled five-vertex tournaments; τ(p²qr)=12; dodecahedron faces ↔ icosahedron vertices under duality. |
| 13 | 14 | 5 | 13 is 2⁸−3⁵ and (3³−1)/2. In the distinct mod-19 clock, 2¹³≡3. Cyclic tournament order 13 has a separately marked automorphism group of order 39. |
| 14 | 24 | 1 | The toroidal K₇ triangulation has 14 faces, giving the 14 vertices of its Heawood dual. C₄=14 counts hexagon triangulations. |
| 15 | 24 | 0 | T₅ counts K₆ edges; 15 perfect matchings ↔ 15 Lagrangians in the four-dimensional binary symplectic space via the named action; first odd optimal hexagon scale is 15=3·5. |
| 16 | 24 | 1 | 2⁴ gives four binary digits and the field F₁₆; 16 marked four-vertex exact ternary frieze signs in the archived convention. |
| 17 | 18 | 1 | Fermat prime 2⁴+1; known negative Collatz cycle starts at −17 in least magnitude; 17 unordered flat stars in the archived catalogue. |
| 18 | 36 | 0 | ord₁₉(2)=18, so primitive order-19 roots first appear over F₂¹⁸. In phase language this is an exponent clock, not a dimension inferred from a visual period. |
| 19 | 20 | 1 | 19=3³−2³ and Eisenstein norm N(5+2ω)=19 for ω²+ω+1=0. The marked triangular quotient gives 19 vertices, 57 edges, 38 faces. |
| 20 | 36 | 1 | Tetrahedral Tet₄=20 ranks four-multiset positions; 20 dodecahedron vertices ↔ 20 icosahedron faces. |
| 21 | 32 | 0 | T₆=21: K₇ and Paley arcs, or Fano flags; the named regular action gives an equivariant bridge below. Also (4−1)(8−1)=21 counts nonzero simple tensors over F₂. |
| 22 | 36 | 0 | 22=2·11. With fourteen erased quartic intercept reports, exact certification costs 22 fully adaptive reads versus 42 in two batches. |
| 23 | 24 | 0 | Binary Golay length 23, and a square-sum Hamiltonian path exists on 1–23. In the marked Golay quotient, 2047=23·89. |
| 24 | 48 | 0 | 24=4!= |
| 25 | 30 | 0 | 25=5²=3²+4²; it also labels the square-sum edges 8–17 and 9–16 by the common sum 25. |

## Three consequences
1. The first single modulus that tells all fourteen apart is **12**. Its projective alphabet has **24** elements and splits into P¹(Z/4) × P¹(F₃). The first factor is three pairs (reduce mod 2); the second is the tetrahedral four-point S₄ action. In fact PGL₂(Z/4) acts as the full 48-element symmetry group on three pairs: it preserves the pairs, its order is 48, and fixing ∞, 0 and 1 already forces a scalar. This is a real CRT/product-action bridge, not a bijection with the twelve five-vertex tournament classes. The smaller modulus 11 already has a twelve-symbol alphabet, but four named pairs collide.
2. Bigger can be worse. Modulus **13** has exactly fourteen symbols but five collisions. The five pairs are (6, −1/2), (4, −1/3), (4, −5/2), (3/2, −2/3), (−1/3, −5/2); three pairs belong to one triple, and the other two are disjoint. Thus the occupied count is **10**: the collision count and missing-rank count differ by one. Moduli 16, 17, 19 and 20 each have a different single exceptional pair; 18 has none. This is an explicit model for why another residue digit may or may not reveal a named coincidence.
3. Use distinct moduli, each individually ambiguous. To survive one erasure, the smallest possible sum of moduli among three reads is **14**, from **{3,4,7}**. To correct one wrong report with four such reads, the smallest sum is **23**, from **{3,5,7,8}**. Each pair of chosen moduli suffices. The read budget here measures modulus sum, not bits or number of ambient symbols. Reading one redundant phase can work because its unresolved *pairs* differ from the others, not merely because their individual collision totals are small.

## Proof and exact audit
Two primitive pairs (a,b),(c,d) collide mod n iff n divides ad−bc: complete the first pair to a unimodular basis over Z, so the determinant is the second coordinate of the second pair in that basis; if zero mod n, primitivity makes the first coordinate a unit. Two moduli together therefore collide exactly on the determinants divisible by their lcm. For three reports, correction of one erasure and for four reports, correction of one unknown error each require that no pair agrees at two coordinates. In the second case this is precisely Hamming distance at least three. The modulus-sum minima reduce to finite checks: any smaller competitor uses only moduli below 23. Neither result uses the unmarked positions of the diagram.

```js
const P=[[1,0],[6,1],[4,1],[3,1],[2,1],[3,2],[1,1],[0,1],[-1,3],[-1,2],[-2,3],[-1,1],[-2,1],[-5,2]];
const det=P.flatMap(([a,b],i)=>P.slice(i+1).map(([c,d])=>Math.abs(a*d-b*c)));
const score=n=>det.filter(x=>x%n===0).length;
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ask=(a,b)=>!score(a*b/gcd(a,b));
function best(k){
 let ret=[];
 function visit(A,s,v){
  if(s>(k===3?14:23))return;
  if(A.length===k){ret.push([s,...A]);return;}
  for(let n=v;n+s<=(k===3?14:23);n++)
   if(score(n)&&A.every(m=>ask(n,m)))visit([...A,n],s+n,n+1);
 }
 visit([],0,2);return ret;
}
if(Array.from({length:25},(_,i)=>score(i+1)).join()!=="91,27,18,12,11,2,6,5,3,2,4,0,5,1,0,1,1,0,1,1,0,0,0,0,0")throw Error("frame");
if(String(best(3))!=="14,3,4,7"||String(best(4))!=="23,3,5,7,8")throw Error("optimum");
```

**Transfer.** For Collatz terminal charts, record the *pair-specific* agreement set of the competing roots. A two-coordinate conjunction rules out a root pair precisely when it removes that pair from the agreement set. Counts of surviving pairs per individual coordinate cannot certify this covering property. The exact projective calculation above is not an exclusion of any positive Collatz orbit.
