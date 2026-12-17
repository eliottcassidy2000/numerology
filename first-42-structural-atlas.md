# Structural atlas of the first 42 positive integers

Scope: 1 through 42. These rows are different views of the *same index* n, not evidence that the processes are causally related. For archived case work, see the numbered directories and the math repo’s [source-first constants index](https://github.com/eliottcassidy2000/math/blob/0de1615015decdc5f46f7997b9b376a1173bc35e/00-navigation/CONSTANTS-INDEX.md). Exact mechanisms, finite observations, and prospective proof tests are separated below.

## Reproducible cross-index

φ counts unit residue classes, μ is Möbius, τ counts positive divisors, and s is the sum of proper divisors. Z is the greedy Zeckendorf expansion in 1,2,3,5,… . P₂ and P₃ are the numbers of nonzero entries in row n of Pascal's triangle modulo 2 and 3. T is ordinary Collatz steps to first hit 1 (odd: 3n+1, even: n/2), and H includes the starting value in the trajectory maximum. The last column lists every distinct neighbor of n in the square-sum graph induced on [1,42].

|n|Factorization|φ|μ|τ|s|Z|P₂|P₃|T|H|Square-sum neighbors|
|---:|:---|---:|---:|---:|---:|:---|---:|---:|---:|---:|:---|
|1|1|1|1|1|0|1|2|2|0|1|3,8,15,24,35|
|2|2|1|-1|2|1|2|2|3|1|2|7,14,23,34|
|3|3|2|-1|2|1|3|4|2|7|16|1,6,13,22,33|
|4|2·2|2|0|3|3|3+1|2|4|2|4|5,12,21,32|
|5|5|4|-1|2|1|5|4|6|5|16|4,11,20,31|
|6|2·3|2|1|4|6|5+1|4|3|8|16|3,10,19,30|
|7|7|6|-1|2|1|5+2|8|6|16|52|2,9,18,29,42|
|8|2·2·2|4|0|4|7|8|2|9|3|8|1,17,28,41|
|9|3·3|6|0|3|4|8+1|4|2|19|52|7,16,27,40|
|10|2·5|4|1|4|8|8+2|4|4|6|16|6,15,26,39|
|11|11|10|-1|2|1|8+3|8|6|14|52|5,14,25,38|
|12|2·2·3|4|0|6|16|8+3+1|4|4|9|16|4,13,24,37|
|13|13|12|-1|2|1|13|8|8|9|40|3,12,23,36|
|14|2·7|6|1|4|10|13+1|8|12|17|52|2,11,22,35|
|15|3·5|8|1|4|9|13+2|16|6|17|160|1,10,21,34|
|16|2·2·2·2|8|0|5|15|13+3|2|12|4|16|9,20,33|
|17|17|16|-1|2|1|13+3+1|4|18|12|52|8,19,32|
|18|2·3·3|6|0|6|21|13+5|4|3|20|52|7,31|
|19|19|18|-1|2|1|13+5+1|8|6|20|88|6,17,30|
|20|2·2·5|8|0|6|22|13+5+2|4|9|7|20|5,16,29|
|21|3·7|12|1|4|11|21|8|6|7|64|4,15,28|
|22|2·11|10|1|4|14|21+1|8|12|15|52|3,14,27,42|
|23|23|22|-1|2|1|21+2|16|18|15|160|2,13,26,41|
|24|2·2·2·3|8|0|8|36|21+3|4|9|10|24|1,12,25,40|
|25|5·5|20|0|3|6|21+3+1|8|18|23|88|11,24,39|
|26|2·13|12|1|4|16|21+5|8|27|10|40|10,23,38|
|27|3·3·3|18|0|4|13|21+5+1|16|2|111|9232|9,22,37|
|28|2·2·7|12|0|6|28|21+5+2|8|4|18|52|8,21,36|
|29|29|28|-1|2|1|21+8|16|6|18|88|7,20,35|
|30|2·3·5|8|-1|8|42|21+8+1|16|4|18|160|6,19,34|
|31|31|30|-1|2|1|21+8+2|32|8|106|9232|5,18,33|
|32|2·2·2·2·2|16|0|6|31|21+8+3|2|12|5|32|4,17|
|33|3·11|20|1|4|15|21+8+3+1|4|6|26|100|3,16,31|
|34|2·17|16|1|4|20|34|4|12|13|52|2,15,30|
|35|5·7|24|1|4|13|34+1|8|18|13|160|1,14,29|
|36|2·2·3·3|12|0|9|55|34+2|4|4|21|52|13,28|
|37|37|36|-1|2|1|34+3|8|8|21|112|12,27|
|38|2·19|18|1|4|22|34+3+1|8|12|21|88|11,26|
|39|3·13|24|1|4|17|34+5|16|8|34|304|10,25,42|
|40|2·2·2·5|16|0|8|50|34+5+1|4|16|8|40|9,24,41|
|41|41|40|-1|2|1|34+5+2|8|24|109|9232|8,23,40|
|42|2·3·7|12|-1|8|54|34+8|8|12|8|64|7,22,39|

## Exact mechanisms worth carrying to other problems

1. **42, 21, 15, 4: triangulations recover a tournament's switching class.** A heptagon has 42 triangulations, 21 total edges, and 15 switching coordinates. A set of whole triangulations reads exactly one bit plus one per covered diagonal; four whole triangulations are necessary and sufficient, and exactly 238 four-banks work. This is a diagonal-cover identity rather than a coincidence about the Catalan number. The [proof and full rank replay](https://github.com/eliottcassidy2000/math/blob/0b5a43ed3658ccbd2dcccb51aaa014ef4ec88ea2/research/littlewood-tournament-switching-polygon-triangulation-rank.md) include a closed formula for all polygon sizes. It does not recover unlabeled tournament isomorphism from triangle counts.
2. **5, 6, 7 → 6, 19, 30: acute triangles and the square-sum graph.** For a<b<c, write the three vertices as (a²+b²−c²)/2, (a²+c²−b²)/2, and (b²+c²−a²)/2. They are positive distinct integers exactly for an acute integer-sided triangle of even perimeter; their pairwise sums recover a²,b²,c². Conversely sorted distinct vertices recover sorted distinct squares in that order. For a cap N≤44, c²≤2N−1≤87, so c≤9. For c≤6 there are no admissible triples. The complete list at c=7,8,9, with required caps, is (5,6,7;30), (5,7,8;44), (5,8,9;60), (6,7,9;47), (7,8,9;48). Hence every cap from 30 to 43, including **42**, has precisely the triangle {6,19,30}; 44 first adds {5,20,44}. This classification does not settle the square-sum Hamilton path problem.
3. **The same square-sum triangle count has a volume law.** Let T₃(N) count triangles in [1,N]. Scale the acute even-perimeter side triples by √N. They form an index-two lattice inside a bounded region with piecewise Lipschitz boundary, giving T₃(N)=κN^(3/2)+O(N) by counting cells meeting the boundary. Using u=a/c, v=b/c gives Jacobian c², and c≤√[2/(1+v²−u²)] at unit cap. Thus κ=(√2/3) times the integral of (1+v²−u²)^(−3/2) over 0<u<v<1, u²+v²>1. This is a concrete lattice-discrepancy bridge, not an identification with the Gauss circle error.
4. **Prime digits, cellular automata, and prime-gap folds.** If n has base-p digits d_i, then P_p(n)=∏(d_i+1): in characteristic p, factor (1+X)^n into ∏(1+X^(p^i))^d_i. The expansions have unique digit addresses and each small binomial coefficient is nonzero mod p. With p=2 this is the impulse support of Rule 90 on its parity sublattice, and it is the parity stencil of iterated absolute differences. At 27, 31, 32, and 42 the binary weights are 16, 32, 2, and 8; ternary weights are 2, 8, 12, and 12. See [Lucas-type source and proof](https://arxiv.org/abs/1301.0251) and the [signed top-stencil theorem](https://github.com/eliottcassidy2000/math/blob/a4e9ffae83a46fbbbb3f01fa60d803373375a734/research/littlewood-gilbreath-top-stencil-dyadic-return-without-layer-signs.md). Parity does not carry the magnitudes that decide the prime-2 wall.
5. **6 and 28 are both triangular and perfect for one algebraic reason.** If q=2^p−1 is prime, then 2^(p−1)q=q(q+1)/2. Multiplicative σ gives σ=(2^p−1)(q+1)=2N. Here p=2,3. This explains this particular intersection, not a claim about odd perfect numbers.
6. **1, 2, 5, 14, 42 are the Catalan counts C₁,…,C₅**, by triangulations of convex polygons with 3,…,7 vertices, full plane binary trees with the specified number of internal nodes, and Dyck words of the specified semilength. Root splitting and shelling give the same convolution; the linear read result above is additional structure. By contrast AGL(1,7) has size 42 because it has seven possible translations and six unit multipliers. Equal cardinality alone does not identify these objects. One explicit obstruction to an equivariant identification under the translations: the seven cyclic relabelings act freely on the heptagon triangulations (a fixed triangulation would have to select a union of 7-element diagonal orbits, but it has four diagonals). Consequently both sets have six seven-orbits, which is enough for noncanonical equivariance for that subgroup, not for a canonical dictionary with the whole affine group.

## Finite sightings and next proof tests

- φ(n)=P₂(n) occurs only at 4,5,10,12 in this table. Equality requires a power-of-two totient, hence every odd prime factor occurs only once and is a Fermat prime: write p−1=2^m and use factorization to see m must be a power of two. The extra constraint is equality of that exponent with popcount(n); the small collision list does not classify the infinite family.
- The ordinary Collatz trajectories of 27,31,41 all reach 9,232 and respectively take 111,106,109 steps. They share a tail; a large maximum is not an obstruction to convergence. Test first-hit anchors and named affine receipts rather than equating residue-table overlap with descent. See [trajectory conventions and open problem](https://arxiv.org/abs/2111.02635) and the [archive's guarded Collatz audit](https://github.com/eliottcassidy2000/math/blob/0de1615015decdc5f46f7997b9b376a1173bc35e/05-knowledge/results/collatz_guards_20260921_synthesis.md).
- The triangle dictionary suggests a new square-sum question: classify complete four-vertex configurations by compatibility of the four acute-side triples, or improve the elementary O(N) lattice error for the triangle count. The latter concerns a curved, parity-filtered three-dimensional region.
- In the polygon reading model, price work after a triangulation is erased, not after an individual diagonal is erased. A diagonal must occur on more pages than the erasure budget. The exact no-erasure result reduces to a book cover; repeated covers with distinct pages and cyclic symmetry constraints give separate problems.
- For Gilbreath, use the digit columns to track precisely which information survives a modular fold. A genuine goal is a location-uniform run bound under weakened prime-gap hypotheses. An illustration of what not to infer: a [two-palette switching witness](https://github.com/eliottcassidy2000/math/blob/4197780fc4307879ecb3a7260af3e272e721f264/research/littlewood-gilbreath-seven-phase-escape-through-wheel-23.md) survives wheel primes through 23, but is not an actual prime construction.

## Table replay

```js
const gcd=(a,b)=>b?gcd(b,a%b):a;
const ar=n=>Array.from({length:n},(_,i)=>i+1);
const fs=[1,2];while(fs.at(-1)+fs.at(-2)<=42)fs.push(fs.at(-1)+fs.at(-2));
const sq=x=>Number.isInteger(Math.sqrt(x));
const mu=n=>{let sign=1;for(let p=2;p<=n;p++)if(n%p===0){n/=p;sign=-sign;if(n%p===0)return 0;}return sign;};
const fac=n=>{let a=[];for(let p=2;p<=n;p++)while(n%p===0){a.push(p);n/=p;}return a.join("·")||"1";};
function row(n){
 const div=ar(n).filter(x=>!(n%x)), phi=ar(n).filter(x=>gcd(x,n)===1).length;
 let u=n,z=[];for(const f of fs.slice().reverse())if(f<=u){z.push(f);u-=f;}
 let t=0,h=n,x=n;while(x!==1&&t<10000){x=x%2?3*x+1:x/2;t++;h=Math.max(h,x);}if(x!==1)throw Error("Collatz cap");
 const p2=2**[...n.toString(2)].filter(x=>x==="1").length;
 const p3=[...n.toString(3)].reduce((v,d)=>v*(+d+1),1);
 const partners=ar(42).filter(x=>x!==n&&sq(x+n)).join(",")||"—";
 return [n,fac(n),phi,mu(n),div.length,div.reduce((a,b)=>a+b,0)-n,z.join("+"),p2,p3,t,h,partners];
}
const values=ar(42).map(row);

if(values.length!==42 || values.filter(x=>x[2]===x[7]).map(x=>x[0]).join()!=="4,5,10,12")throw Error("atlas");
const acute=[];
for(let c=3;c<=9;c++)for(let a=1;a<c;a++)for(let b=a+1;b<c;b++)
 if((a+b+c)%2===0&&a*a+b*b>c*c)acute.push([a,b,c,(b*b+c*c-a*a)/2]);
if(JSON.stringify(acute)!=="[[5,6,7,30],[5,7,8,44],[5,8,9,60],[6,7,9,47],[7,8,9,48]]")throw Error("square triangles");
```
