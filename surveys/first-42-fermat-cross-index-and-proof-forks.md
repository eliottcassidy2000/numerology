# First 42 positive integers: exact cross-index and proof leads

This is a map of **1 through 42**, linked to the existing number ledgers. The last column deliberately mixes proved identities and explicitly independent occurrences; numerical agreement alone is not a transfer. All computational columns are exactly reproducible. **φ** counts units, **τ** divisors, **σ** the divisor sum, **p(n)** integer partitions, **R90** the number of nonzero cells at step n from one Rule 90 impulse, and **T** the first-hit time to 1 under the shortcut Collatz map (even x/2, odd (3x+1)/2). These are finite Collatz computations, not a termination theorem.

| n | Prime factors | φ | τ | σ | p(n) | R90 | T | Connections |
|---:|:---|---:|---:|---:|---:|---:|---:|:---|
| [1](../1/) | 1 | 1 | 1 | 1 | 1 | 2 | 0 | Multiplicative identity and empty product; the only positive unit of ℤ. The one-vertex tournament has an empty comparison table of rank zero. |
| [2](../2/) | 2 | 1 | 2 | 3 | 2 | 2 | 1 | First prime; binary parity of the absolute-difference array is the XOR of its parents. The degree-two Moore graph of diameter two is C₅. |
| [3](../3/) | 3 | 2 | 2 | 4 | 3 | 4 | 5 | First odd prime and triangle edge count. A Fano line has three nonzero vectors in its two-dimensional subspace, and 3=2+1 is the first Fermat prime. |
| [4](../4/) | 2^2 | 2 | 3 | 7 | 5 | 2 | 2 | Tetrahedral vertex count; smallest nontrivial square. A marked Hamilton spine on four tournament vertices leaves three free arcs, hence eight labelled charts. |
| [5](../5/) | 5 | 4 | 2 | 6 | 7 | 4 | 4 | Pentagon and second Fermat prime. C₃=5 counts pentagon triangulations; C₅ is also notation for the graph, not that Catalan index. |
| [6](../6/) | 2·3 | 2 | 4 | 12 | 11 | 4 | 6 | First perfect number and 3!. Also the six chords off a fixed five-vertex Hamilton spine: 2⁶=64 possible orientations. |
| [7](../7/) | 7 | 6 | 2 | 8 | 15 | 8 | 11 | Fano point count and Mersenne prime 2³−1. Also the degree of the 50-vertex Hoffman–Singleton graph, not its order. |
| [8](../8/) | 2^3 | 4 | 4 | 15 | 22 | 2 | 3 | First nontrivial cube; cube vertex count. Eight is the smallest noncyclic group order supporting a quaternion group. |
| [9](../9/) | 3^2 | 6 | 3 | 13 | 30 | 4 | 13 | First odd composite; 3². An order-three Latin square has nine cells; the same nine is not the count of its order-three symbols. |
| [10](../10/) | 2·5 | 4 | 4 | 18 | 42 | 4 | 5 | Triangular edge count of K₅ and vertex count of the Petersen graph. Decagon and pentagon have different roles in the Moore model. |
| [11](../11/) | 11 | 10 | 2 | 12 | 56 | 8 | 10 | First two-digit prime. The ternary Golay code has length eleven; this is independent of 11 occurring in the factorization of 2¹⁰−1. |
| [12](../12/) | 2^2·3 | 4 | 6 | 28 | 77 | 4 | 7 | Cube edge count, and |A₄|, the order of the rotation group of a regular tetrahedron. Twelve is also 3×4, the denominator of ζ(−1) with a minus sign. |
| [13](../13/) | 13 | 12 | 2 | 14 | 101 | 8 | 7 | Fibonacci F₇ and a prime for which 2 has order 12. The archived three-plane ternary frieze ceiling is 13, and its cyclic extremizer requires named labels. |
| [14](../14/) | 2·7 | 6 | 4 | 24 | 135 | 8 | 12 | Catalan C₄: triangulations of a hexagon. The Heawood graph has 14 vertices, obtained from seven Fano points and seven lines. |
| [15](../15/) | 3·5 | 8 | 4 | 24 | 176 | 16 | 12 | Edges of K₆ and perfect matchings on six named vertices (5·3·1). Also the 15 nonzero vectors in F₂⁴; these are different objects. |
| [16](../16/) | 2^4 | 8 | 5 | 31 | 231 | 2 | 4 | 4² and the order of a binary 4-cube vertex set. Equal 16-element sets can carry incompatible affine and cyclic structures. |
| [17](../17/) | 17 | 16 | 2 | 18 | 297 | 4 | 9 | Third Fermat prime, 2⁴+1, and hypotenuse in 8²+15²=17². The latter is an isometry equation, not a primality argument. |
| [18](../18/) | 2·3^2 | 6 | 6 | 39 | 385 | 4 | 14 | 2·3²; |(ℤ/19)×|. In the nearby modulus 18 the unit group instead has only six elements. |
| [19](../19/) | 19 | 18 | 2 | 20 | 490 | 8 | 14 | Centered hexagonal number 1+3·2·3 and prime. The residue of 19 modulo 7 is 5, a generator of (ℤ/7)×. |
| [20](../20/) | 2^2·5 | 8 | 6 | 42 | 627 | 4 | 6 | Dodecahedron vertex count and icosahedron face count, exchanged by duality. Its proper divisors sum to 22. |
| [21](../21/) | 3·7 | 12 | 4 | 32 | 792 | 8 | 6 | Triangular edge count of K₇ and Fibonacci F₈. It is also 3·7, the first composite formed from those two Moore degrees. |
| [22](../22/) | 2·11 | 10 | 4 | 36 | 1002 | 8 | 11 | Fourth pentagonal number 4(3·4−1)/2. Aliquot sum of 20; these are two formulas with no structural identification asserted. |
| [23](../23/) | 23 | 22 | 2 | 24 | 1255 | 16 | 11 | Binary Golay length; prime and member of the 11/23 Golay pair. The familiar 89-syndrome-per-cell quotient is (2¹¹−1)/23. |
| [24](../24/) | 2^3·3 | 8 | 8 | 60 | 1575 | 4 | 8 | 4! and the number of rotational symmetries of a cube. Also the length of the extended binary Golay code; equal sizes do not identify the group with the coordinate set. |
| [25](../25/) | 5^2 | 20 | 3 | 31 | 1958 | 8 | 16 | 5² and 3²+4². A 5×5 square has 25 cells by the product rule, not by the Pythagorean rearrangement. |
| [26](../26/) | 2·13 | 12 | 4 | 42 | 2436 | 8 | 8 | 3³−1; the nonzero vectors of F₃³ give 26 directed nonzero representatives, or 13 projective directions. Also 26=5²+1². |
| [27](../27/) | 3^3 | 18 | 4 | 40 | 3010 | 16 | 70 | 3³ and cube volume at side 3. The Collatz seed and the archived cyclic-tournament order both use 27, with unrelated dynamics. |
| [28](../28/) | 2^2·7 | 12 | 6 | 56 | 3718 | 8 | 13 | Triangular edge count of K₈ and the second perfect number. It is the first in this table that is both perfect and triangular after 6. |
| [29](../29/) | 29 | 28 | 2 | 30 | 4565 | 16 | 13 | Hypotenuse in 20²+21²=29², and a member of the twin-prime pair (29,31). |
| [30](../30/) | 2·3·5 | 8 | 8 | 72 | 5604 | 16 | 13 | Primorial 2·3·5 and dodecahedron/icosahedron edge count. Both polyhedra share the count by duality, not by their prime factorization. |
| [31](../31/) | 31 | 30 | 2 | 32 | 6842 | 32 | 67 | Mersenne prime 2⁵−1 and the number of points of PG(4,2). The latter count uses the fact that over F₂ every projective point has one nonzero vector. |
| [32](../32/) | 2^5 | 16 | 6 | 63 | 8349 | 2 | 5 | 2⁵; counts all five-bit tapes. The marks on such a tape matter: a count of 32 does not determine an orbit or a stopping time. |
| [33](../33/) | 3·11 | 20 | 4 | 48 | 10143 | 4 | 18 | 3·11; same totient as 25 (20). Also 33=1²+4²+4², a representation that carries no multiplicative readout. |
| [34](../34/) | 2·17 | 16 | 4 | 54 | 12310 | 4 | 10 | 2·17 and Fibonacci F₉. The successor identity 34=13+21 lies in the same additive recurrence as those two Fibonacci entries. |
| [35](../35/) | 5·7 | 24 | 4 | 48 | 14883 | 8 | 10 | C(7,3)=35, the number of point triples on seven labels; exactly seven are lines in the Fano plane. Also the fifth tetrahedral number. |
| [36](../36/) | 2^2·3^2 | 12 | 9 | 91 | 17977 | 4 | 15 | 6² and triangular edge count of K₉. The same square is also 1³+2³+3³ by the sum-of-cubes identity. |
| [37](../37/) | 37 | 36 | 2 | 38 | 21637 | 8 | 15 | Centered hexagonal number 1+3·3·4 and prime; pair it with 19 as consecutive members of the same figurate family. |
| [38](../38/) | 2·19 | 18 | 4 | 60 | 26015 | 8 | 15 | 2·19 and 6²+1²+1². It shares φ=18 with 19 and τ=4 with 27, not their factor type. |
| [39](../39/) | 3·13 | 24 | 4 | 56 | 31185 | 16 | 23 | 3·13 and the largest nonzero alternating Smith scale of the archived cyclic 13-tournament. |
| [40](../40/) | 2^3·5 | 16 | 8 | 90 | 37338 | 4 | 7 | 5·8 and φ(41). The path clock below separately records what happens to seed 40; no inference from its totient is used. |
| [41](../41/) | 41 | 40 | 2 | 42 | 44583 | 8 | 69 | Euler’s n²+n+41 is prime for n=0,…,39, then equals 41² at n=40. Also the prime side of the archived 20–41–42 comparison. |
| [42](../42/) | 2·3·7 | 12 | 8 | 96 | 53174 | 8 | 7 | C₅=42 for heptagon triangulations. Also 1/2+1/3+1/7+1/42=1 and a certified first seed for an all-count Mondrian construction, not proof that 42 is the smallest possible tile count. |

## Exact bridges and what they buy

1. **Binary Pascal ↔ Catalan valuations.** The Rule 90 row in diagonal coordinates is (1+z)^n over F₂. It has 2^s₂(n) nonzero coefficients by binary factorization, where s₂ counts bits. Legendre's formula gives v₂(C_m)=s₂(m+1)−1 for the Catalan numbers. Thus **R90(m+1)=2·2^v₂(C_m)**. At m=5, C₅=42 has valuation 1, and Rule 90 row 6 has four occupied positions. Same mechanism, not just matching 42s: the carry count determines the entire support cardinality. It does not determine signed coefficients or integer heights in Gilbreath.
2. **14 and 15: an exact infinite join hiding behind a finite coincidence.** Among 1–42, {14,15} is the only collision of the pair (σ,T), and τ=4 also agrees. Their first six shortcut itineraries are distinct, both have four odd steps, and meet at 20. In fact for every k≥0 the pair 14+64k and 15+64k has its first *synchronous* meeting at 20+81k after six steps. The residues mod 64 fix the six branch choices; the checked affine trajectories in the replay have different intercepts and noncrossing slopes until the sixth step. This extrapolates the join, not equality of divisor statistics, and does not yield a descending fork above all k.
3. **Arithmetic fingerprints: when two reports are enough.** In 1–42, (φ,σ) is injective. The first failure, scanning in order of the larger member, is (175,183) with (φ,σ)=(120,248): 175=5²·7, 183=3·61. Multiplying both members by any k coprime to 175·183 preserves the collision. But on products pq of two distinct primes the pair is injective at *all* sizes: σ+φ=2(pq+1), and σ−φ=2(p+q), so the roots are recovered by a quadratic. This proves why a two-observer dictionary succeeds on one family and fails in a neighboring mixed-factor family. Within 1–42, (φ,T) has just one collision, {13,42}; extra divisor data resolves it. The exact cutoff 175/183 is finite-tested, not a general classification.
4. **6, 8, 15, 21, 28, 36: shared triangular carrier.** These recur in several counts, but the exact equivalence available here is between the binomial staircase and the set of unordered vertex pairs. At size 5, `C(5,2)−4=6` makes the spine have six free chord bits; only after marking the endpoints can those bits be used in the [64/Sudoku weighted join](https://github.com/eliottcassidy2000/math/blob/ec0d020015d6c826f9417e8b8824b792156cd331/research/fermat-sudoku-64-tilings-eight-by-eight-stack-gluing.md). A coordinate-dependent count is not an unlabeled tournament count.
5. **13, 27, 39: what the metric and Smith marks retain.** The [ternary 13-ceiling](https://github.com/eliottcassidy2000/math/blob/c1ecd76d23a8da230ae2fce004f31e093c81b0ac/research/tournament-simplex-three-ternary-planes-cyclic-13-stabilizer.md) and [paired integral scales 1,1,1,3,3,39](https://github.com/eliottcassidy2000/math/blob/b9d591b6d01d604892555eb57ec4dcaa6e97eb7f/research/tournament-ternary-thirteen-integral-simplex-and-smith-clocks.md) are two readings of the *same marked chart*, unlike the [size-27 cyclic distance fibers](https://github.com/eliottcassidy2000/math/blob/a7bd8ca4ed21c3035fe4ac301634b1c908043f4c/research/circulant-tournament-prime-cube-exact-simplex-metric-fibers.md), which are another family. Proof target: transport named supports at different primes while controlling real sign and height, not just rank.
6. **42: three witnesses, not one proof.** The Catalan count is a polygon-dissection recurrence ([A000108](https://oeis.org/A000108)). The Egyptian identity comes from 21+14+6+1=42 and gives an exact hyperbolic (2,3,7) angle deficit π/42. The [42-tile certificate](https://github.com/skyho0526/perfect-mondrian-partition/blob/17e4caa35884f07043b6e4f767c47334f754e091/PerfectMondrian/Final.lean) together with the [all-count ladder](https://github.com/eliottcassidy2000/each-problem/blob/4287613e5b11dd9df552a04c4d91ecf0b2337778/mondrian/perfect-squares-every-count-from-42.md) supplies every tiling count ≥42. No known map in this index turns an heptagon triangulation into those equal-area integer tiles or determines the minimum. The [20–41–42 comparison](https://github.com/eliottcassidy2000/math/blob/a0d56c5607ce0fe302f6ffdbf00736310b995c67/05-knowledge/results/aliquot_20_41_42_equivariant_comparison_and_rank_budget_20261209.md) has a separate test: it disproves an equivariant fit of a 41-clock into the chosen 42-cell carrier.

## Research forks

- **Gilbreath:** compare integer signed carries on two cones with identical Pascal support size; an exact XOR support bridge must not be confused with a bound on the incoming odd wall. Start with the [two-defect residue-zero prime frontier](https://github.com/eliottcassidy2000/math/blob/cb19473b24f5df56a16f32e79fe8642762ecf268/research/fermat-gilbreath-zero-residue-all-twelve-gap-budgets.md) and the newly verified [attaining 9-prime block](https://github.com/eliottcassidy2000/math/blob/65e089c017ec70ce817af520167bdfbc62639f89/research/gilbreath-two-twelve-gaps-residue-zero-nine-consecutive-prime-witness.md). For the next 11/14 cases, measure guard cost separately from prime placement.
- **Collatz:** distinguish early synchronous joins from actual descent. In the 14/15 family the join is above both sources for all k≥0; a valid certificate must include height and time of a later crossing, not just modular coincidence.
- **Absolute shtuka:** the [curved Witt symbol calculation](https://github.com/eliottcassidy2000/math/blob/a0d56c5607ce0fe302f6ffdbf00736310b995c67/05-knowledge/results/absolute_habiro_curved_brauer_witt_symbols_all_precisions_20261210.md) uses two marked cyclic symbols at every precision in a particular model. Test whether a comparison preserves the homomorphism and prime marks, not merely how many symbols occur. No arithmetic absolute shtuka is constructed.
- **Moore/tournaments:** compare named induced cuts against spectrum and circulation, not degree against order. The [Hoffman–Singleton theorem](https://doi.org/10.1147/rd.45.0497) concerns diameter two; testing a finite chart does not settle degree 57.
- **Mondrian:** use the all-count existence ladder to seed congruence-free gadgets; checking a prescribed seam is different from forcing that seam, choosing the menu, or solving a packing complexity question.

## Replay

```js
const gcd=(x,y)=>{while(y)[x,y]=[y,x%y];return x;};
const T=x=>x%2?(3*x+1)/2:x/2;
const A=[];
for(let n=1;n<=183;n++){
 let p=0,s=0,d=0,x=n,t=0;
 for(let i=1;i<=n;i++){p+=+(gcd(i,n)===1);if(n%i===0)s+=i,d++;}
 while(x!==1){x=T(x);if(++t>10000)throw Error("range");}
 A.push({n,p,s,d,t});
}
const pairs=(keys,R)=>{const M=new Map();for(let q of R){const k=keys.map(j=>q[j]).join();M.set(k,[...(M.get(k)||[]),q.n]);}return [...M.values()].filter(v=>v.length>1);};
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
if(!eq(pairs(["p","s"],A),[[175,183]]))throw Error("first collision");
if(!eq(pairs(["s","t"],A.slice(0,42)),[[14,15]])||!eq(pairs(["p","t"],A.slice(0,42)),[[13,42]]))throw Error("42 census");
const orbit=x=>{let y=x+64,a=[];for(let i=0;i<=6;i++){a.push([x,y-x]);x=T(x);y=T(y);}return a;};
const [x,y]=[orbit(14),orbit(15)];
if(!eq(x[6],[20,81])||!eq(y[6],[20,81])||x.slice(0,6).some(([a,b],i)=>a>=y[i][0]||b>y[i][1]))throw Error("affine join");
const part=Array(43).fill(0);part[0]=1;for(let j=1;j<=42;j++)for(let k=j;k<=42;k++)part[k]+=part[k-j];
const support=n=>2**Array.from(n.toString(2)).filter(x=>x==="1").length;
```
