# The first 25 Farey half-turn repairs, with a carry test

Use the picture's rational boundary marks, not an assumed meaning of the colored labels. The [classical Farey/frieze correspondence](https://ems.press/journals/lem/articles/13623) uses primitive determinants. The archive puts those determinants next to [Gaussian/Pythagorean geometry](https://github.com/eliottcassidy2000/math/blob/f59a7549b08467551bab01b099de3c546d04d1f9/01-canon/theorems/THM-3333-gaussian-square-farey-pythagorean-triangular-light-cone.md), [nonunit frieze pivots](https://github.com/eliottcassidy2000/math/blob/f59a7549b08467551bab01b099de3c546d04d1f9/research/frieze-nonunit-pivot-exact-sl2-gauge-orbits.md), and [converse pairs](https://github.com/eliottcassidy2000/math/blob/83973c6a756b8381d3c0f84c9b6627941a41f582/05-knowledge/results/six_tutte_collatz_20261116/COUNTS.md). The following test keeps both named rays.

Represent the two points by primitive columns \(v,w\), choosing signs so \(n=\det[v,w]>0\). A unimodular relabelling sends the columns to \((1,0),(u,n)\). The remaining shear changes \(u\) by multiples of \(n\), and \(\gcd(u,n)=1\). Thus ordered pair phases are exactly the \(\varphi(n)\) units modulo \(n\) (one phase at \(n=1\)). The canonical half-turn \(S\) sends \(v\mapsto w,\ w\mapsto-v\). In normalized coordinates,
\[
 S=\begin{pmatrix}u&-(u^2+1)/n\\ n&-u\end{pmatrix}.
\]
The largest sublattice of \(\mathbb Z^2\) on which \(S\) is an automorphism is \(\mathbb Z^2\cap S\mathbb Z^2\), since \(S^2=-1\). Its index is \(d=n/\gcd(n,u^2+1)\): in these coordinates the second coordinate must be divisible by \(d\), with no other constraint. In the original frame \(S=(vv^\top+ww^\top)J/n\) for \(J=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\). This tests any two labelled points.

Swapping the endpoints acts by \(u\mapsto-u^{-1}\), as is seen by replacing the columns with \((w,-v)\). Integral half-turns are exactly the fixed phases, so the unordered count is \((\varphi+f)/2\) for \(f\) roots of \(-1\bmod n\). This is the same counting mechanism as pairing converse tournaments, not an identification of those classes.

## Four checks

1. **The picture realizes both fixed phases at 13.** For \((3/2,-2/3)\) the primitive directions are orthogonal, and companion \((1,1)\) gives phase 8. For \((-5/2,-1/3)\) take columns \((-5,2),(1,-3)\); they are not orthogonal, but their determinant is 13 and companion \((2,-1)\) gives phase 5. Both companions form determinant-one bases with the corresponding first column. These are distinct ordered phases even after forgetting the endpoint order, since both are fixed.
2. **3 → 5, then 13, 17, 25.** Index 3 has no integral half-turn. Index 5 is the first odd nondegenerate success. The criterion is that \(n\) be a primitive Gaussian norm: no prime \(3\bmod4\) divides \(n\) and \(4\nmid n\). This follows from the roots of \(-1\) at each prime power; equivalently a primitive Gaussian factorization chooses only one conjugate prime at each odd split prime, and at most one dyadic factor. The odd rungs \(5,13,17,25\) give primitive triples \((3,4,5),(5,12,13),(8,15,17),(7,24,25)\). This is an exact Pythagorean bridge, not a statement about Moore graphs.
3. **13 passes both filters; 25 separates them.** [Hardy's parent atlas](https://github.com/eliottcassidy2000/numerology/blob/ad625185ee630bee58e992165cc0922357c1e8d2/atlases/first-25-farey-parents-square-sums-rule90.md) uses the parent split \(a,n-a\) with \(a\equiv u^{-1}\bmod n\), and Rule 90 keeps carry-free splits. On integral reversals these tests combine as \(a(n-a)\equiv1\bmod n\) and \(a\,\&\,(n-a)=0\). Only \(13=5+8\) passes both from 2 to 25. At 25 the reversible split is \(7|18\), exactly the edge the carry read deletes and [the square-sum census](https://github.com/eliottcassidy2000/math/blob/ec3217ae2898e935b070f4846ea63ecf3fc72e9e/research/first-25-square-sum-seam-and-beatty-degree-threshold.md) needs in every Hamilton path. Next joint passes: \(29=12+17\) and \(41=9+32\). To generate further candidates, use \(a(n-a)=kn+1\), or \((a-k)(n-a-k)=k^2+1\), then test the binary carries.
4. **25 is the first three-level repair.** Its 20 phases split \(2,8,10\) across indices \(1,5,25\), witnessed by \(u=7,2,1\). In [Nemenyi's cyclic observer atlas](https://github.com/eliottcassidy2000/numerology/blob/a5dba9844ba7c4917baf158d586178cb3962a548/atlas/first-25-farey-determinants-cyclic-rule90-marked-observer.md), the symmetric read identifies \(u,-u\) and yields 10 classes at 25; endpoint swap instead yields 11. Forgetting both gives 6 by the four fixed counts \(20,0,2,2\) for identity, negation, negative inversion and inversion. One determinant, three quotients.

In the [Carmichael map](https://github.com/eliottcassidy2000/math/blob/f59a7549b08467551bab01b099de3c546d04d1f9/05-knowledge/results/root_change_carmichael_chamber_20261107/CARMICHAEL_MAP.md), the exponent \(\lambda\) is separate from the totient conjecture. Here 15, 16, and 20 all have \((\varphi,\lambda)=(8,4)\) but repair sets \(\{3,15\},\{8\},\{2,10\}\). Neither arithmetic register recovers the marked seam.

| n | φ | λ | integral fixed | unordered | repair index : ordered phases |
|---:|---:|---:|---:|---:|:---|
| 1 | 1 | 1 | 1 | 1 | 1:1 |
| 2 | 1 | 1 | 1 | 1 | 1:1 |
| 3 | 2 | 2 | 0 | 1 | 3:2 |
| 4 | 2 | 2 | 0 | 1 | 2:2 |
| 5 | 4 | 4 | 2 | 3 | 1:2, 5:2 |
| 6 | 2 | 2 | 0 | 1 | 3:2 |
| 7 | 6 | 6 | 0 | 3 | 7:6 |
| 8 | 4 | 2 | 0 | 2 | 4:4 |
| 9 | 6 | 6 | 0 | 3 | 9:6 |
| 10 | 4 | 4 | 2 | 3 | 1:2, 5:2 |
| 11 | 10 | 10 | 0 | 5 | 11:10 |
| 12 | 4 | 2 | 0 | 2 | 6:4 |
| 13 | 12 | 12 | 2 | 7 | 1:2, 13:10 |
| 14 | 6 | 6 | 0 | 3 | 7:6 |
| 15 | 8 | 4 | 0 | 4 | 3:4, 15:4 |
| 16 | 8 | 4 | 0 | 4 | 8:8 |
| 17 | 16 | 16 | 2 | 9 | 1:2, 17:14 |
| 18 | 6 | 6 | 0 | 3 | 9:6 |
| 19 | 18 | 18 | 0 | 9 | 19:18 |
| 20 | 8 | 4 | 0 | 4 | 2:4, 10:4 |
| 21 | 12 | 6 | 0 | 6 | 21:12 |
| 22 | 10 | 10 | 0 | 5 | 11:10 |
| 23 | 22 | 22 | 0 | 11 | 23:22 |
| 24 | 8 | 2 | 0 | 4 | 12:8 |
| 25 | 20 | 20 | 2 | 11 | 1:2, 5:8, 25:10 |

### Exact replay

```js
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a), lcm=(a,b)=>a*b/gcd(a,b);
const rows=[],j=[];
for(let n=1;n<=41;n++){
 const U=Array.from({length:n},(_,u)=>u).filter(u=>gcd(u,n)===1),H={};let L=1;
 for(const u of U){
  const d=n/gcd(n,u*u+1);H[d]=(H[d]||0)+1;
  let x=u%n,k=1;for(;x!==1%n;x=x*u%n)k++;L=lcm(L,k);
  if(n>1&&u*2<=n&&(u&(n-u))===0&&d===1)j.push([n,u,n-u]);
 }
 const f=H[1]||0;
 if(n<=25)rows.push([n,U.length,L,f,(U.length+f)/2,Object.entries(H).map(([a,b])=>a+":"+b).join(", ")]);
}
if(JSON.stringify(j)!=="[[13,5,8],[29,12,17],[41,9,32]]"||
   JSON.stringify(rows.at(-1))!=='[25,20,20,2,11,"1:2, 5:8, 25:10"]')throw Error("audit");
console.log(rows);
```
