# The first 42 naturals: arithmetic, structures, and tests

Read each number as a directory of observations, not as an argument by association. Where there is a map, equation, or invariant, name it. If there is only another appearance of the same numeral, leave it as a comparison. This index uses 1 through 42; the existing archive has material for every entry.

## Comparable measurements

- φ counts units modulo n; λ is the exponent of their group; I counts the units whose square is 1, including the identity.
- π is the period of the Fibonacci pair (0,1); α is the first positive index with Fibonacci entry 0. Modulo 1 use the one-state convention.
- Z is the actual Zeckendorf sum using 1,2,3,5,…, not a digitwise rule for addition. R is the number of odd entries in Pascal row n, equivalently the number of live cells of the single Rule 90 pulse on the infinite line at time n. It is 2^(binary population count of n), from factoring (1+x)^n in characteristic two.
- P counts nonempty, nondecreasing multiplicative cores of product n. A core C with entries at least 2 is completed to a sum–product equality by adding n−sum(C) copies of 1; P includes the trivial singleton for n>1 and excludes the empty core at n=1. These are concrete enumerations, not multiplicative independence statements.
- J is the least common negative time for doubling and the Fibonacci matrix at an odd modulus. A blank means unavailable or no aligned negative sign. See the [proof note](https://github.com/eliottcassidy2000/math/blob/aa1b69cb759bb808f76bf5f46f8979795436d234/research/first-42-three-proof-tests-clock-sign-ducci-marked-cycles.md) for the compatibility criterion, the nonlinear difference-ring count, and the marked tournament bridge.

| n | Factors | φ | λ | I | π | α | Z | R | P | J |
|--:|:--|--:|--:|--:|--:|--:|:--|--:|--:|--:|
| [1](../1) | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 0 | — |
| [2](../2) | 2 | 1 | 1 | 1 | 3 | 3 | 2 | 2 | 1 | — |
| [3](../3) | 3 | 2 | 2 | 2 | 8 | 4 | 3 | 4 | 1 | — |
| [4](../4) | 2^2 | 2 | 2 | 2 | 6 | 6 | 3+1 | 2 | 2 | — |
| [5](../5) | 5 | 4 | 4 | 2 | 20 | 5 | 5 | 4 | 1 | 10 |
| [6](../6) | 2·3 | 2 | 2 | 2 | 24 | 12 | 5+1 | 4 | 2 | — |
| [7](../7) | 7 | 6 | 6 | 2 | 16 | 8 | 5+2 | 8 | 1 | — |
| [8](../8) | 2^3 | 4 | 2 | 4 | 12 | 6 | 8 | 2 | 3 | — |
| [9](../9) | 3^2 | 6 | 6 | 2 | 24 | 12 | 8+1 | 4 | 2 | — |
| [10](../10) | 2·5 | 4 | 4 | 2 | 60 | 15 | 8+2 | 4 | 2 | — |
| [11](../11) | 11 | 10 | 10 | 2 | 10 | 10 | 8+3 | 8 | 1 | — |
| [12](../12) | 2^2·3 | 4 | 2 | 4 | 24 | 12 | 8+3+1 | 4 | 4 | — |
| [13](../13) | 13 | 12 | 12 | 2 | 28 | 7 | 13 | 8 | 1 | 42 |
| [14](../14) | 2·7 | 6 | 6 | 2 | 48 | 24 | 13+1 | 8 | 2 | — |
| [15](../15) | 3·5 | 8 | 4 | 4 | 40 | 20 | 13+2 | 16 | 2 | — |
| [16](../16) | 2^4 | 8 | 4 | 4 | 24 | 12 | 13+3 | 2 | 5 | — |
| [17](../17) | 17 | 16 | 16 | 2 | 36 | 9 | 13+3+1 | 4 | 1 | — |
| [18](../18) | 2·3^2 | 6 | 6 | 2 | 24 | 12 | 13+5 | 4 | 4 | — |
| [19](../19) | 19 | 18 | 18 | 2 | 18 | 18 | 13+5+1 | 8 | 1 | — |
| [20](../20) | 2^2·5 | 8 | 4 | 4 | 60 | 30 | 13+5+2 | 4 | 4 | — |
| [21](../21) | 3·7 | 12 | 6 | 4 | 16 | 8 | 21 | 8 | 2 | — |
| [22](../22) | 2·11 | 10 | 10 | 2 | 30 | 30 | 21+1 | 8 | 2 | — |
| [23](../23) | 23 | 22 | 22 | 2 | 48 | 24 | 21+2 | 16 | 1 | — |
| [24](../24) | 2^3·3 | 8 | 2 | 8 | 24 | 12 | 21+3 | 4 | 7 | — |
| [25](../25) | 5^2 | 20 | 20 | 2 | 100 | 25 | 21+3+1 | 8 | 2 | 50 |
| [26](../26) | 2·13 | 12 | 12 | 2 | 84 | 21 | 21+5 | 8 | 2 | — |
| [27](../27) | 3^3 | 18 | 18 | 2 | 72 | 36 | 21+5+1 | 16 | 3 | — |
| [28](../28) | 2^2·7 | 12 | 6 | 4 | 48 | 24 | 21+5+2 | 8 | 4 | — |
| [29](../29) | 29 | 28 | 28 | 2 | 14 | 14 | 21+8 | 16 | 1 | — |
| [30](../30) | 2·3·5 | 8 | 4 | 4 | 120 | 60 | 21+8+1 | 16 | 5 | — |
| [31](../31) | 31 | 30 | 30 | 2 | 30 | 30 | 21+8+2 | 32 | 1 | — |
| [32](../32) | 2^5 | 16 | 8 | 4 | 48 | 24 | 21+8+3 | 2 | 7 | — |
| [33](../33) | 3·11 | 20 | 10 | 4 | 40 | 20 | 21+8+3+1 | 4 | 2 | — |
| [34](../34) | 2·17 | 16 | 16 | 2 | 36 | 9 | 34 | 4 | 2 | — |
| [35](../35) | 5·7 | 24 | 12 | 4 | 80 | 40 | 34+1 | 8 | 2 | — |
| [36](../36) | 2^2·3^2 | 12 | 6 | 4 | 24 | 12 | 34+2 | 4 | 9 | — |
| [37](../37) | 37 | 36 | 36 | 2 | 76 | 19 | 34+3 | 8 | 1 | 342 |
| [38](../38) | 2·19 | 18 | 18 | 2 | 18 | 18 | 34+3+1 | 8 | 2 | — |
| [39](../39) | 3·13 | 24 | 12 | 4 | 56 | 28 | 34+5 | 16 | 2 | — |
| [40](../40) | 2^3·5 | 16 | 4 | 8 | 60 | 30 | 34+5+1 | 4 | 7 | — |
| [41](../41) | 41 | 40 | 40 | 2 | 40 | 20 | 34+5+2 | 8 | 1 | — |
| [42](../42) | 2·3·7 | 12 | 6 | 4 | 48 | 24 | 34+8 | 8 | 5 | — |

## One map or distinction at each number

1. Multiplicative identity; the one-vertex tournament has exactly one Hamiltonian path. In a product–sum core, adjoining a 1 changes only the sum. [Archive](../1).
2. First prime, first doubling scale, and characteristic of XOR. A binary cone reads Pascal coefficients modulo 2; it does not retain magnitudes. [Archive](../2).
3. The directed triangle and a total order are the two three-vertex tournaments; the third root of unity and three-way branching are separate roles. [Archive](../3).
4. Four tournament classes at order four; the tetrahedron is a literal four-face boundary. Square 2² is also a single-bit Pascal scale. [Archive](../4).
5. First odd modulus where both sign clocks meet (at 10); first Fermat prime after 3; C₃=5 bracketings gives an independent Catalan role. [Archive](../5).
6. T₃=6, 3!=6, and 1+2+3=1·2·3. The old defect-normal-form proof distinguishes the product–sum structure from just seeing the same six. [Archive](../6).
7. K₇ begins the 7→21→42 oriented-arc ladder; QR differences produce the Paley tournament because −1 is a nonsquare. [Archive](../7).
8. 2³ gives a Boolean cube and one odd coefficient at each endpoint of row 8. In the separate order-four tiling chart, 1+1+1+5=8 counts named fibers. [Archive](../8).
9. 3²; first odd prime square. The doubling and Fibonacci signs occur, but their 2-parts disagree, so no common negative time. [Archive](../9).
10. T₄=10 and the number of edges of K₅. It is also the first shared negative clock time modulo 5. [Archive](../10).
11. First prime after 7; 2¹⁰≡1 mod 11. Its Fibonacci clock has period 10 but never reaches −I: equal full periods do not suffice. [Archive](../11).
12. 3·4, and the cut between the two adjacent aliquot facts σ(12)=28 and s(12)=16. For triangles it is the perimeter of 3–4–5. [Archive](../12).
13. Fibonacci 13 is also prime. The clocks have lengths 12 and 28, meet negatively at 42, and do not agree at their first separate negative times. [Archive](../13).
14. C₄=14 is the next Catalan count; 2·7 is a doubled seven-vertex label count, not the same species. [Archive](../14).
15. T₅=15 and 2⁴−1; odd table size on the signed Collatz ladder. Label 15 is a table address, not a claim of a unique orbit. [Archive](../15).
16. 2⁴ and 4² agree via genuine exponentiation. An unbounded cyclic difference system at dyadic length eventually vanishes; finite-cap lifetime is a different invariant. [Archive](../16).
17. Fermat prime 2⁴+1; −1 belongs to both sign clocks but their periods 8 and 36 disagree in valuation. [Archive](../17).
18. 2·3², part of the strong tournament marked-cycle count 648=18·36. Its 2-primary unit involution count is much smaller than that integer factorization might suggest. [Archive](../18).
19. Prime 19 carries a doubling sign but no Fibonacci matrix sign; the distinct mod-19 seam in the Collatz arms is only an address unless paths truly meet. [Archive](../19).
20. 4·5 and tetrahedral number C(6,3). The old zero-insertion process yields tetrahedral layers by iterated sums, not by factoring 20. [Archive](../20).
21. T₆=21, exactly the number of choices of an unordered edge on seven vertices. A tournament chooses one direction independently for each of these 21 positions. [Archive](../21).
22. 2·11, and the 22 omitted even positions in either nine-site gap-budget template. The necessary guard cutoff is 29, which is not a count of holes. [Archive](../22).
23. Prime 23 is 3 mod 4 (Paley) and a Golay code length. The centroid cell count 89 comes from 2047/23 on the code side, not merely from this Paley modulus. [Archive](../23).
24. 4!, Pisano period π(24)=24 and exponent-two unit ring; 24×27=648 is the separate first marked-cycle discrepancy. [Archive](../24).
25. 5², fourth positive square after 1; primitive 7–24–25 triple. The common sign phase lifts from 10 mod 5 to 50 mod 25. [Archive](../25).
26. 2·13; φ(26)=12 tracks unit addressing, while the 42-time sign theorem is about odd modulus 13 with 2 invertible. [Archive](../26).
27. 3³; the two same-metric cyclic masks are distinguished by short path counts only from seven vertices. Classical Collatz seed 27 is a separate use of the number. [Archive](../27).
28. T₇=28, also a perfect number, and the Fibonacci matrix period mod 13; these are three computations, not a single identity. [Archive](../28).
29. First order in the strong marked-cycle construction (27+2); also the sharp small-prime guard limit for the nine-site templates. [Archive](../29).
30. 2·3·5 and the first three-prime wheel. The two signed tracks can share many residues, so the CRT sign is not guaranteed by local existence. [Archive](../30).
31. 2⁵−1, the order-five doubling modulus with 2⁵≡1; no scalar negative half-turn. It is also an alias in the earlier period-five modular comparison. [Archive](../31).
32. 2⁵, one more than 31; size and period behavior must be checked on their different arithmetic objects. A power-of-two cyclic XOR row is a nilpotent case. [Archive](../32).
33. 3·11 has a doubling sign but no Fibonacci sign. This isolates an obstruction even before trying to align the two periods. [Archive](../33).
34. Fibonacci 34 and 2·17. The 27-board mask 34 is a separate label; the replay deliberately does not infer any Fibonacci structure from that label. [Archive](../34).
35. 5·7; 1²+3²+5²=35, whereas the 5–7 prime wheel has modulus 35 by CRT. The same factors do not identify those two models. [Archive](../35).
36. 6²=T₈, triangular-square coincidence with Pell reformulation (2k+1)²−8m²=1. Independent use: the order-37 doubling clock has period 36. [Archive](../36).
37. Prime 37 gives the other prime class within 1–42 with the same nonsplit sign mechanism as 13. Common negative time 342 lies outside the atlas range. [Archive](../37).
38. 2·19, twice the modular seam prime. Thirty-eight is separately the unmarked even-hole count in the minimum-budget 14-site templates. [Archive](../38).
39. 3·13: both factors have doubling signs, but different 2-parts, so the product does not. This pinpoints a genuine local-to-global failure. [Archive](../39).
40. 5×8 and 40=6²+2². The number 40 is also π(15), which differs from unit-group exponent 4. [Archive](../40).
41. Prime 41 is the explicit counterexample to aligning two individually visible negative signs. The first sign times differ by a factor of two. [Archive](../41).
42. 2·3·7, oriented arcs of K₇, and C₅=42 bracketings. Separately 42 is the actual common negative time mod 13 and the largest order in the marked-cycle sweep. [Archive](../42).

## Deep links and shared mechanisms

- **Geometry and counting:** the older [7–21–42 arc ledger](https://github.com/eliottcassidy2000/math/blob/6a4ae5ca05bd35865282086ccafb6d9a262a083f/04-computation/seven_21_42_70_s90ck.py) distinguishes choices from possible arc labels. [Marked score/frieze simplex](https://github.com/eliottcassidy2000/abstract-structures/blob/main/abstract-concepts/m3c-marked-score-frieze-and-tournament-simplex.md) distinguishes data from a sign normalization. The new gated cycle polynomial in the proof note separates equal-metric tournaments all the way through 42.
- **Arithmetic clocks and phase:** the [June Pisano/involution thread](https://github.com/eliottcassidy2000/math/blob/6a4ae5ca05bd35865282086ccafb6d9a262a083f/01-canon/theorems/THM-486-involution-modulus-is-pisano-modulus.md) and [October two-sheet classification](https://github.com/eliottcassidy2000/math/blob/6a4ae5ca05bd35865282086ccafb6d9a262a083f/01-canon/theorems/THM-4792-two-sheets-mod-odd-m-merged-centre-reflections-unit-shift-and-alternation-classification.md) share a rigorous CRT question. Compare the positive and negative times before equating clocks.
- **Arithmetic repair:** the [May product–sum defect normal form](https://github.com/eliottcassidy2000/math/blob/6a4ae5ca05bd35865282086ccafb6d9a262a083f/01-canon/theorems/THM-361-product-sum-defect-normal-form.md) lets one variable (the number of ones) absorb the exact deficit. [Guarded prime-run templates](https://github.com/eliottcassidy2000/math/blob/ce698e4ecfb66055f4f4397e369b9680b0e44487/research/gilbreath-residue-zero-prime-run-sharp-crt-composite-guards.md) instead have named addresses whose congruences must all coexist. A common total does not turn one problem into the other.
- **Dynamics:** [Cap-three contact and dyadic delay](https://github.com/eliottcassidy2000/abstract-structures/blob/main/abstract-concepts/gilbreath-cap-three-single-contact-dyadic-delay.md) suggests the exact finite-ring maximum-lifetime proof. To transfer this to the actual prime differences, one still needs a bound on mixed-height backward cones as depth grows. The finite result does not provide one.

Open next tests: prime-gap trains with two admissible gap lengths; sign-compatible rough moduli beyond the two easy prime progressions; distinguishing orientations after erasing the marked gate. Equal numbers alone are not evidence in any of these tests.

## Arithmetic replay

```js
const run=()=>{
const gcd=(a,b)=>b?gcd(b,a%b):a, lcm=(a,b)=>a/gcd(a,b)*b;
const factor=n=>{const r=[];for(let p=2;p*p<=n;p++)if(n%p===0){let e=0;while(n%p===0){n/=p;e++;}r.push([p,e]);}if(n>1)r.push([n,1]);return r;};
const fib=n=>{let a=0,b=1%n,k=0,z=0,h=0;do{[a,b]=[b,(a+b)%n]; k++;if(!z&&!a)z=k;if(a===0&&b===n-1)h=k;}while(a!==0||b!==1%n);return [k,z,n>2?h:null];};
const ord=(a,n)=>{let v=1%n,k=0,h=0;do{v=v*a%n;k++;if(v===n-1)h=k;}while(v!==1%n);return [k,n>2?h:null];};
const Z=[1,2];while(Z.at(-1)<42)Z.push(Z.at(-1)+Z.at(-2));const zec=n=>{const z=[];for(let i=Z.length-1;i>=0;i--)if(Z[i]<=n){z.push(Z[i]);n-=Z[i];}return z;};
const PS=(n)=>{const parts=[];function rec(m,low,P){if(m===1){if(P.length&&n>=P.reduce((a,b)=>a+b,0))parts.push(P);return;}for(let j=low;j<=m;j++)if(m%j===0)rec(m/j,j,[...P,j]);}rec(n,2,[]);return parts;};
const out=[];
for(let n=1;n<=42;n++){
 const U=Array.from({length:n},(_,a)=>a).filter(a=>gcd(a,n)===1), phi=U.length,lambda=U.reduce((l,a)=>lcm(l,ord(a,n)[0]),1), inv=U.filter(a=>a*a%n===1%n).length;
 const [P,z,fm]=fib(n); const p=n>1&&n%2?ord(2,n):null;const v2=a=>{let e=0;while(a&&a%2===0){e++;a/=2;}return e;};
 const joint=p&&p[1]&&fm&&v2(p[0])===v2(P)?lcm(p[0],P)/2:null;
 out.push({n,F:factor(n),phi,lambda,inv,P,z,fm,p,joint,Z:zec(n),r:2**n.toString(2).replace(/0/g,'').length,PS:PS(n).length});
}
return out;

};
const a=run();
if(a.length!==42 || a[23].P!==24 || a[41].joint!==null ||
 a.filter(x=>x.joint).map(x=>x.n).join()!=="5,13,25,37")throw Error("atlas");
```
