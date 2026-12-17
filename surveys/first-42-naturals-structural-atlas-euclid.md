# A proof-led cross-index for 1–42

**Scope.** The first 42 positive integers, examined as quantities in different carriers, not as causes. This is a cross-index alongside the per-number archive; it does not replace earlier entries. **Coincidence, not implication** whenever two carriers merely share a number. An exact identity inside one carrier is not itself a bridge to the other.

In the table: Z is greedy Zeckendorf using 1,2,3,5,…; s(n) is the sum of proper positive divisors; descent is the first shortcut Collatz value strictly less than n, as steps → landing value; lower ports are all smaller vertices adjacent to n in the square-sum graph; the final column is support size in the infinite single-seed Rule 90 row at time n. The independent cyclic-ring rank and period columns for **every** n appear in the [exact ring census](https://github.com/eliottcassidy2000/math/blob/b0d0f58d68b3cac5557c45e03ed4ef0ff3837709/research/rule90-one-neighbor-clock-and-first-42-ring-spectrum.md); applying the infinite support formula to a cyclic ring would lose wrap cancellations.

| n | Z | s(n) | Collatz first descent | Lower square-sum ports | Infinite Rule 90 support |
|---:|:---|---:|:---|:---|---:|
| 1 | 1 | 0 | none | ∅ | 2 |
| 2 | 2 | 1 | 1→1 | ∅ | 2 |
| 3 | 3 | 1 | 4→2 | 1 | 4 |
| 4 | 3+1 | 3 | 1→2 | ∅ | 2 |
| 5 | 5 | 1 | 2→4 | 4 | 4 |
| 6 | 5+1 | 6 | 1→3 | 3 | 4 |
| 7 | 5+2 | 1 | 7→5 | 2 | 8 |
| 8 | 8 | 7 | 1→4 | 1 | 2 |
| 9 | 8+1 | 4 | 2→7 | 7 | 4 |
| 10 | 8+2 | 8 | 1→5 | 6 | 4 |
| 11 | 8+3 | 1 | 5→10 | 5 | 8 |
| 12 | 8+3+1 | 16 | 1→6 | 4 | 4 |
| 13 | 13 | 1 | 2→10 | 3, 12 | 8 |
| 14 | 13+1 | 10 | 1→7 | 2, 11 | 8 |
| 15 | 13+2 | 9 | 7→10 | 1, 10 | 16 |
| 16 | 13+3 | 15 | 1→8 | 9 | 2 |
| 17 | 13+3+1 | 1 | 2→13 | 8 | 4 |
| 18 | 13+5 | 21 | 1→9 | 7 | 4 |
| 19 | 13+5+1 | 1 | 4→11 | 6, 17 | 8 |
| 20 | 13+5+2 | 22 | 1→10 | 5, 16 | 4 |
| 21 | 21 | 11 | 2→16 | 4, 15 | 8 |
| 22 | 21+1 | 14 | 1→11 | 3, 14 | 8 |
| 23 | 21+2 | 1 | 5→20 | 2, 13 | 16 |
| 24 | 21+3 | 36 | 1→12 | 1, 12 | 4 |
| 25 | 21+3+1 | 6 | 2→19 | 11, 24 | 8 |
| 26 | 21+5 | 16 | 1→13 | 10, 23 | 8 |
| 27 | 21+5+1 | 13 | 59→23 | 9, 22 | 16 |
| 28 | 21+5+2 | 28 | 1→14 | 8, 21 | 8 |
| 29 | 21+8 | 1 | 2→22 | 7, 20 | 16 |
| 30 | 21+8+1 | 42 | 1→15 | 6, 19 | 16 |
| 31 | 21+8+2 | 1 | 56→23 | 5, 18 | 32 |
| 32 | 21+8+3 | 31 | 1→16 | 4, 17 | 2 |
| 33 | 21+8+3+1 | 15 | 2→25 | 3, 16, 31 | 4 |
| 34 | 34 | 20 | 1→17 | 2, 15, 30 | 4 |
| 35 | 34+1 | 13 | 4→20 | 1, 14, 29 | 8 |
| 36 | 34+2 | 55 | 1→18 | 13, 28 | 4 |
| 37 | 34+3 | 1 | 2→28 | 12, 27 | 8 |
| 38 | 34+3+1 | 22 | 1→19 | 11, 26 | 8 |
| 39 | 34+5 | 17 | 8→38 | 10, 25 | 16 |
| 40 | 34+5+1 | 50 | 1→20 | 9, 24 | 4 |
| 41 | 34+5+2 | 1 | 2→31 | 8, 23, 40 | 8 |
| 42 | 34+8 | 54 | 1→21 | 7, 22, 39 | 8 |

## 42 cross-links and cautions
- **1.** The odd shortcut fixed cycle uses 1 and 2; the origin bit of an impulse is already blind after one step.
- **2.** Opposite field residues merge under the trace; characteristic two is what makes the Rule 90 overlap XOR.
- **3.** Triangle size, first odd cycle. Paley over F₃ gives the directed 3-cycle.
- **4.** Four vertices carry six free tournament edge bits. Four unlabeled tournament classes are a different count.
- **5.** C₅ is the degree-two diameter-two Moore graph; size 15 first creates a square-sum copy.
- **6.** Exactly C(4,2) edge bits on four vertices; also the first positive perfect number.
- **7.** F₇ supports a Paley tournament. There are seven nonzero 3-bit vectors; this alone does not identify its orientation.
- **8.** Eight orientations of a labelled three-vertex carrier; also eight tiles in the marked size-four metagraph model, with different carriers unless a mark is fixed.
- **9.** The multiplier on a Collatz 110 block is 9/8 after translation. Nine-cell Rule 90 has stable period 7, not 9.
- **10.** C(5,2) edge pins on five labelled vertices. Independently the mod-5 wheel turns the quartic named-pair requirement into a one-step bound.
- **11.** Doubling mod 23 has order 11; its two multiplicative orbits are not the 11 Hamilton-path value on five vertices.
- **12.** The twelve-cell binary ring has stable rank 8 and period 4; this is not a twelve-phase frieze lift.
- **13.** F₂[𝑥]/(𝑥¹³−1) has a size-63 stable Rule 90 clock; contrast offset 13 at width 39, which hides modes.
- **14.** First nontrivial connected induced square-sum graph; it has three leaves and no spanning path.
- **15.** Adds the first square-sum odd cycle, and a spanning path. Also C(6,2), the number of labelled edge pins on six vertices.
- **16.** The time-15 infinite Rule 90 row has 16 cells. A width-16 ring goes entirely to zero by step 8.
- **17.** Fermat prime. Since 2⁴≡−1 mod 17, inverse-root traces have period dividing 15; the exact period is 15.
- **18.** Order of doubling mod 19. Quotient by sign gives nine phases.
- **19.** Paley tournament order. Its stable binary Rule 90 clock equals the one at 27 (511), not its multiplicative doubling order.
- **20.** C(6,3) ordered-shore assignments, or ten complementary pairs after quotienting; the mark determines which number applies.
- **21.** C(7,2) tournament edge pins and also 21 points of PG(2,4). Coincidence, not implication.
- **22.** The ordinary Collatz edge 7→22 and the actual third-difference value 22 in the narrow-band prime witness are unrelated occurrences.
- **23.** Doubling mod 23 has order 11, so sign-quotienting does not halve the order. Its stable Rule 90 period is 2047.
- **24.** 4! relabelings; a labelled orbit can be smaller by a stabilizer. Also the stable Rule 90 period on 40 cells.
- **25.** A square and an order for Paley graphs, not tournaments over F₂₅: −1 is a square.
- **26.** Order of F₂₇×; its 13 negation pairs distinguish the coordinate mark from the ambient size.
- **27.** Field size and Collatz seed. The cyclic Rule 90 period is 511; this does not describe the Collatz orbit.
- **28.** C(8,2) tournament edge choices; 28 is independently an aliquot fixed point.
- **29.** Doubling to the 14th power is −1 mod 29; exact Rule 90 clock 16383 reflects the inverse-root quotient.
- **30.** Largest vertex of the first square-sum triangle {6,19,30}.
- **31.** First 2-connected square-sum order; the stable Rule 90 period stays 31 if the width changes to 33.
- **32.** Whole width-32 Rule 90 ring dies in 16 steps. Its Collatz shortcut halving is not what causes the extinction.
- **33.** 2⁵≡−1 mod 33 gives exactly the same Rule 90 clock as 31, for an explicit Frobenius reason.
- **34.** Width 34 doubles the stable clock of width 17. Zeckendorf picks a single Fibonacci summand here, independently.
- **35.** Width 35 has stable clock 4095, equal to the full 39 clock; only a named sensor can say what survives at each offset.
- **36.** Square 6²; stable clock 28 is a separate width-36 calculation. Neither says anything about 36-element monodromy.
- **37.** Stable clock 87381 by exact order reduction, not just the field-size upper bound 262143.
- **38.** Doubling the width 19 doubles stable period 511 to 1022, not squaring it.
- **39.** At offset 13 a sensor misses order-13 roots, reducing 4095 to 1365. The neighbor retains 4095.
- **40.** The stable binary ring clock is 24, numerically equal to 4! but unrelated to tetrahedral relabeling.
- **41.** The width-41 clock is 1023, as at 25. Maximum field order alone does not explain all observable reductions.
- **42.** Width 42 has rank 40 after one step and stable clock period 126. Its proximity to depth 127 is a coincidence, not a proof.

## What actually transfers

1. **Rule 90: address the sensor, not just the ring size.** The [proof](https://github.com/eliottcassidy2000/math/blob/b0d0f58d68b3cac5557c45e03ed4ef0ff3837709/research/rule90-one-neighbor-clock-and-first-42-ring-spectrum.md) starts from the doubling/inversion mark and distinguishes the nilpotent sector from the stable phase. Every ring has an adjacent bit reading its full eventual single-seed period; its center is blind. At width 39 a farther sensor at offset 13 loses a factor three. This is an exact observation test for marked state encodings. Next: ask if a nested Rule 30/tournament carrier can recover a *named* local port without a supplied vertex registration. Rule 90's linear proof does not itself extend to the nonlinear Rule 30 update.
2. **Square-sum: an incremental connectivity mechanism.** First connected nontrivial board: 14; first vertex-2-connected: 31; first vertex-3-connected: 71; first vertex-4-connected: 97. The finite proof enumerates removed sets (replay below). If a smaller connected base is known and `(√n+k)^2 ≤ 2n−1`, the next k square roots after √n give k distinct lower ports for the newly added n. Adding one vertex with at least k distinct neighbors to a k-connected graph preserves k-connectivity; the inequality holds past the corresponding base for k=1,2,3,4. This closes the connectivity thresholds, not Hamiltonicity at arbitrary large order. At 14 the graph is a 13-edge tree with leaves 8,9,10. At 15 the new ports 1 and 10 create C₅ on 1,3,6,10,15 and produce spanning path 8,1,15,10,6,3,13,12,4,5,11,14,2,7,9. The first triangle is {6,19,30}: three distinct edge squares u<v<w yield three positive vertices iff u+v>w and their sum is even, with largest vertex (v+w−u)/2. Restricting largest vertex≤30 leaves only 25,36,49. Next: look for an explicit port-pair splice that preserves a spanning path, which connectivity alone cannot do.
3. **Collatz and overlapping triangles: a controllable shared parameter.** T^j(2^n−1)=3^j·2^(n−j)−1 for 0≤j≤n, giving exactly n initial odd shortcuts, by direct induction. Independently, at time 63 the Rule 90 impulse has all 64 parity-compatible sites occupied, since (1+X)^63 has all coefficients 1 over F₂. Two impulses with separation 2(64−n) share exactly n physical sites. Their XOR loses exactly 2n sites relative to two disjoint rows. This matches a parameter, not the dynamics. Next: compare the odd-block endpoint's extra residue and integer height with a **separately marked** overlap seam; a count alone cannot encode an eventual Collatz descent.
4. **Field screen and prime-run screen have different transports.** In an odd finite field with quadratic sign χ, the additive correlation at all nonzero shifts is −1. Scaling reduces to shift 1; the number of solutions y²=x(x+1) is q−1 via (2x+1−2y)(2x+1+2y)=1, and is also q+Σχ(x)χ(x+1). This explains an exact field correlation, not a pointwise addition-preserving chart from F₂₇ to Z/27Z. Separately the [depth-three prime-run proof](https://github.com/eliottcassidy2000/math/blob/9a57d81108ed44d4c2c3465646ef2a4fb39e7497/research/gilbreath-depth-three-six-value-mod-four-prime-wheel.md) needs comparison heights mod 4 and an actual prime wheel; it cannot be replaced by the quadratic-sign calculation.

## Compact checks
The Rule 90 support comes from (1+X)^n=∏(1+X^(2^j)) over the set bits of n; each subset produces a distinct exponent. The greedy Zeckendorf rule is used only to tabulate, not to infer a Collatz invariant. The Collatz column is exact only for these 42 starts. In the square graph, testing every (k−1)-set of removals suffices (if a smaller cut exists it can be extended without destroying both surviving sides when n≥k+1).

```js
const rows=(()=>{
const F=[1,2];while(F.at(-1)<42)F.push(F.at(-1)+F.at(-2));
const isq=x=>Number.isInteger(Math.sqrt(x));
const R=[];
for(let n=1;n<=42;n++){
 let z=n;const Z=[];for(const f of [...F].reverse())if(f<=z){Z.push(f);z-=f;}
 let y=n,j=0,seen=new Set();while(y>=n&&!seen.has(y)){seen.add(y);y=y%2?(3*y+1)/2:y/2;j++;}
 const A=Array.from({length:n-1},(_,i)=>i+1).filter(d=>n%d===0).reduce((a,b)=>a+b,0);
 const S=Array.from({length:n-1},(_,i)=>i+1).filter(d=>isq(n+d));
 const W=2**[...n.toString(2)].filter(x=>x==="1").length;
 R.push([n,Z.join("+"),A,y<n?j+"→"+y:"none",S.join(", ")||"∅",W]);
}
return R;})();
console.log(rows);
const thresholds=(()=>{
function G(n){return Array.from({length:n},(_,x)=>Array.from({length:n},(_,j)=>j).filter(j=>j!==x&&Number.isInteger(Math.sqrt(x+j+2))));}
function minD(n){return Math.min(...G(n).map(a=>a.length))}
function cut(n,k) {
 const a=G(n);if(a.some(x=>x.length<k))return "degree";
 const bit=new Uint8Array(n), queue=new Int16Array(n), S=[];
 function check(){const root=bit.indexOf(0);queue[0]=root;bit[root]=2;let h=0,t=1;while(h<t){for(const v of a[queue[h++]])if(!bit[v]){bit[v]=2;queue[t++]=v;}}for(let j=0;j<t;j++)bit[queue[j]]=0;return t===n-k+1;}
 function ls(lo,j){if(!j)return check()?null:[...S];for(let i=lo;i<=n-j;i++){bit[i]=1;S.push(i+1);const r=ls(i+1,j-1);S.pop();bit[i]=0;if(r)return r;}return null;}
 return ls(0,k-1);
}
const ans=[];for(let k=1;k<=4;k++){let n=k+1;for(;n<=150;n++){if(!cut(n,k))break;}ans.push([k,n,cut(n-1,k),minD(n)]);}
return ans;
})();
if(thresholds.map(x=>x[1]).join()!=="14,31,71,97")throw Error("connectivity thresholds");
```
