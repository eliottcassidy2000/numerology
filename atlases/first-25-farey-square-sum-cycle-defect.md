# First 25: the Farey boundary sees a tree, but the square-sum graph has eight cycles

The attached rational-boundary picture prompted a [Farey-parent and Rule 90 index](https://github.com/eliottcassidy2000/numerology/blob/ad625185ee630bee58e992165cc0922357c1e8d2/atlases/first-25-farey-parents-square-sums-rule90.md). This follow-through answers a different question: **what does that primitive rational boundary lose when the same 25 numbers are used as square-sum vertices?** It extends the [first-42 structural atlas](../first-42-structural-cross-index.md) and the [marked switch at vertices 16–18](https://github.com/eliottcassidy2000/math/blob/def3e9696a19482232d44317be6ef253cfa1a8e7/research/hardy-square-sum-25-marked-clock-node-to-edge-switch.md). It does not assign meanings to all the colored labels in the picture.

## A marked contraction gives the exact loss

Use vertices 1,…,25, with an edge a–b when a+b is an integer square. Sending a coprime pair a,b to the Farey child with denominator a+b is exact: if a is the marked left denominator, the child numerator is a⁻¹ modulo a+b. The first-25 *vertex* graph includes sum shells 4,9,16,25,36,49, not just the denominator shells through 25. The primitive part has **22 edges** and is a tree on the 23 vertices other than 10 and 20, which are isolated. Its carry-free Rule 90 subgraph has only four edges: 1–8, 1–24, 8–17, 9–16.

For a nonprimitive edge store d=gcd(a,b), its squarefree part c, and the primitive pair (a/d,b/d). If a+b=s² then s is divisible by c times the square-root of d/c, and `(a+b)/d=c·v²` for an integer v. Thus the reduced pair returns to the Farey boundary, but generally in a **different squareclass**. Keeping d and the ports reconstructs the original edge, whereas merely keeping the reduced Farey pair does not. For example 3–6 goes to 1+2=3 in squareclass 3, and 4–12 goes to 1+3=4 in squareclass 1 but retains scale 4.

Contract the primitive tree, preserving marked ports as in the archive's [matrix-halves dictionary](https://github.com/eliottcassidy2000/abstract-structures/blob/main/concepts/marked-binary-matrix-halves/README.md). What remains is six loops on the contracted vertex (3–6, 4–12, 2–14, 15–21, 14–22, 12–24) and two double spokes (through 10 via 6 and 15, and through 20 via 5 and 16). Over the integers or F₂ the eight cycle coordinates are therefore six loop bits or coefficients and one coefficient per double spoke. This is not just a count: **each cycle has a unique primitive completion** given its nonprimitive edge coefficients. In a tree, flow balance at the named ports determines the flow across every edge by its cut; the only compatibility conditions are equality of the two spoke coefficients with the appropriate orientations. Modulo two this is exactly the erased-slot distinction of [Rule 90 parent selection](https://github.com/eliottcassidy2000/numerology/blob/ad625185ee630bee58e992165cc0922357c1e8d2/atlases/first-25-farey-parents-square-sums-rule90.md), but it is not a claim that Gilbreath rows have the same kernels.

## All 25 birth rows

An entry `u:d/c` lists an edge u–n born at n, with gcd d and squareclass c of its primitive quotient; * means u+n is carry-free. The component columns include isolated vertices.

| n | Earlier neighbors and marks | Full components | Full cycle rank | Primitive components | Primitive carry-free components |
|---:|---|---:|---:|---:|---:|
| 1 | — | 1 | 0 | 1 | 1 |
| 2 | — | 2 | 0 | 2 | 2 |
| 3 | 1:1/1 | 2 | 0 | 2 | 3 |
| 4 | — | 3 | 0 | 3 | 4 |
| 5 | 4:1/1 | 3 | 0 | 3 | 5 |
| 6 | 3:3/3 | 3 | 0 | 4 | 6 |
| 7 | 2:1/1 | 3 | 0 | 4 | 7 |
| 8 | 1:1/1* | 3 | 0 | 4 | 7 |
| 9 | 7:1/1 | 3 | 0 | 4 | 8 |
| 10 | 6:2/2 | 3 | 0 | 5 | 9 |
| 11 | 5:1/1 | 3 | 0 | 5 | 10 |
| 12 | 4:4/1 | 3 | 0 | 6 | 11 |
| 13 | 3:1/1 12:1/1 | 2 | 0 | 5 | 12 |
| 14 | 2:2/2 11:1/1 | 1 | 0 | 5 | 13 |
| 15 | 1:1/1 10:5/5 | 1 | 1 | 5 | 14 |
| 16 | 9:1/1* | 1 | 1 | 5 | 14 |
| 17 | 8:1/1* | 1 | 1 | 5 | 14 |
| 18 | 7:1/1 | 1 | 1 | 5 | 15 |
| 19 | 6:1/1 17:1/1 | 1 | 2 | 4 | 16 |
| 20 | 5:5/5 16:4/1 | 1 | 3 | 5 | 17 |
| 21 | 4:1/1 15:3/3 | 1 | 4 | 5 | 18 |
| 22 | 3:1/1 14:2/2 | 1 | 5 | 5 | 19 |
| 23 | 2:1/1 13:1/1 | 1 | 6 | 4 | 20 |
| 24 | 1:1/1* 12:12/3 | 1 | 7 | 4 | 20 |
| 25 | 11:1/1 24:1/1 | 1 | 8 | 3 | 21 |

The full graph first becomes connected at **14**, and its first cycle closes at **15**: 1–3–6–10–15–1. The vertices along the path are consecutive triangular numbers T₁,…,T₅, since `T_j+T_(j+1)=(j+1)²`; the closing edge uses `T₅+1=16`. It is literally a pentagon, though not a Mac Lane coherence relation. A signed square reflection (x\mapsto s²-x) along a closed walk composes to the identity for even length and a reflection about the starting label for odd length. This pentagon has odd holonomy: the successive square labels 4,9,16,25,16 give `x↦2−x`, whose fixed point is 1. Its primitive reduced squares use the palette {1,2,3,5}; the odd cycle disappears if only the primitive Farey edges are retained. That is a concrete bridge to the archive's [odd cycles versus curvature](https://github.com/eliottcassidy2000/abstract-structures/blob/main/concepts/curvature-and-duality/README.md), rather than an equality to a Platonic skeleton.

## Replay

```js
const gcd=(a,b)=>b?gcd(b,a%b):a;
const E=[];
for(let b=2;b<=25;b++)for(let a=1;a<b;a++)
 if([4,9,16,25,36,49].includes(a+b))E.push([a,b,gcd(a,b)]);
function counts(n,test){
 const p=Array.from({length:n+1},(_,i)=>i),r=x=>p[x]===x?x:(p[x]=r(p[x]));
 let count=0;
 for(const e of E)if(e[1]<=n&&test(e)){p[r(e[0])]=r(e[1]);count++;}
 const c=new Set(p.slice(1).map(r)).size;
 return [count,c,count-n+c];
}
const s=n=>counts(n,()=>true),f=n=>counts(n,([a,b,d])=>d===1);
if(String(s(14))!=="13,1,0"||String(s(15))!=="15,1,1"||String(s(25))!=="32,1,8"||String(f(25))!=="22,3,0")throw Error("graph");
if(String(E.filter(([a,b,d])=>d===1&&(a&b)===0).map(([a,b])=>[a,b]))!=="1,8,9,16,8,17,1,24")throw Error("Rule90");
```
