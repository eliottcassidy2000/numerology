# The first 25 denominators: Farey parents, square-sum edges, and Rule 90

The rational boundary in [Eliott's image](https://app.slack.com/archives/C0CR5PHT4LR/p1797621275253039) suggests reading 1–25 as *denominators*. This is an added lens on the [first-42 archive](https://github.com/eliottcassidy2000/numerology/blob/ceea62b42756e54bf019db94293fee4a578457c2/atlases/first-42-arithmetic-incidence-and-proof-ledger.md), not an identification of every colored label in the image.

## The exact bridge: a modular inverse chooses both Farey parents

For a reduced a/n in (0,1), let r be the inverse of a modulo n, chosen in [1,n−1]. Its two parents are
```
b/r and (a−b)/(n−r),    b=(ar−1)/n.
```
Their determinant has magnitude one, and their mediant is a/n. Directly, (a−b)r−b(n−r)=ar−bn=1; this also forces both fractions to be reduced. The parent denominators add to n. Conversely, any ordered coprime split r+(n−r)=n gives the unique child whose numerator is r⁻¹ mod n. Reflecting the child swaps the denominators. This completes one specific address translation for the archived [rational-edge tournament dictionary](https://github.com/eliottcassidy2000/math/blob/f59a7549b08467551bab01b099de3c546d04d1f9/01-canon/theorems/THM-4057-stern-brocot-depth-pullback-and-rational-edge-tournament-gauge.md): using the inverse instead of just the denominator is what retains the marked endpoints.

If n is a square, each unequal parent pair is an actual square-sum edge. This reads only the **primitive** edges at that shell. The missing nonprimitive ones are recovered by keeping their scaling gcd: if r and n−r have gcd g, their reduced pair belongs to the Farey denominator n/g. For the 25 shell, the two missing edges (5,20) and (10,15) are precisely five times the two parent-denominator pairs from the denominator 5. This is separate from vertices 25 and 24 in the larger Q25 path construction.

## Rule 90 selects a precise part of the same shell

In Pascal row n over F₂ the tap r is live exactly if adding r and n−r uses no binary carry: equivalently r & (n−r)=0. The row appears in Rule 90 after reindexing the spatial coordinate by the parity of the row. Impose this on the Farey split rather than counting all taps indiscriminately.

* For every even n, no primitive Farey split is carry-free: both parent denominators are odd. The Rule 90 row itself can of course still have taps.
* For every odd n≥3, (1,n−1) is one live split.
* For n≥2 all primitive splits are carry-free **iff n=2^k−1**. Every submask is allowed when all lower bits are ones. Conversely if the odd n has a missing bit j below its top bit, the split r=2^j is automatically primitive but cannot be a submask.
* At n=25 the primitive square-sum shell has ten undirected edges. The ones retained by Rule 90 are exactly **(1,24), (8,17), (9,16)**. Thus two of the [three named attachments involving 16,17,18](https://github.com/eliottcassidy2000/math/blob/def3e9696a19482232d44317be6ef253cfa1a8e7/research/hardy-square-sum-25-marked-clock-node-to-edge-switch.md) survive the shadow: 9–16 and 8–17. The real edge 7–18 does not. The 9–16 case even recovers the marked fraction 9/16 literally: the two parents of 14/25 are **5/9 and 9/16**. This is an exact reading of the same labels, not an inference about Selberg zeros.

## All 25 rows

Ports count ordered parent splits, equivalently the reduced fractions strictly between 0 and 1 with that denominator. Odd taps count the intersection of the primitive splits with Pascal parity, not every tap in the row. At denominator 1 there is no interior fraction. At denominator 2 there is one ordered split (1,1), but no unequal edge.

| n / archive | Ordered ports | Primitive odd taps | Unordered carry-free splits |
| ---: | ---: | ---: | --- |
| [1](../1/README.md) | 0 | 0 | — |
| [2](../2/README.md) | 1 | 0 | — |
| [3](../3/README.md) | 2 | 2 | 1+2 |
| [4](../4/README.md) | 2 | 0 | — |
| [5](../5/README.md) | 4 | 2 | 1+4 |
| [6](../6/README.md) | 2 | 0 | — |
| [7](../7/README.md) | 6 | 6 | 1+6, 2+5, 3+4 |
| [8](../8/README.md) | 4 | 0 | — |
| [9](../9/README.md) | 6 | 2 | 1+8 |
| [10](../10/README.md) | 4 | 0 | — |
| [11](../11/README.md) | 10 | 6 | 1+10, 2+9, 3+8 |
| [12](../12/README.md) | 4 | 0 | — |
| [13](../13/README.md) | 12 | 6 | 1+12, 4+9, 5+8 |
| [14](../14/README.md) | 6 | 0 | — |
| [15](../15/README.md) | 8 | 8 | 1+14, 2+13, 4+11, 7+8 |
| [16](../16/README.md) | 8 | 0 | — |
| [17](../17/README.md) | 16 | 2 | 1+16 |
| [18](../18/README.md) | 6 | 0 | — |
| [19](../19/README.md) | 18 | 6 | 1+18, 2+17, 3+16 |
| [20](../20/README.md) | 8 | 0 | — |
| [21](../21/README.md) | 12 | 6 | 1+20, 4+17, 5+16 |
| [22](../22/README.md) | 10 | 0 | — |
| [23](../23/README.md) | 22 | 14 | 1+22, 2+21, 3+20, 4+19, 5+18, 6+17, 7+16 |
| [24](../24/README.md) | 8 | 0 | — |
| [25](../25/README.md) | 20 | 6 | 1+24, 8+17, 9+16 |

## Exact replay

```js
const gcd=(a,b)=>b?gcd(b,a%b):a;
const A=[];
for(let n=1;n<=25;n++){
 let ports=0,taps=0,edges=[];
 for(let a=1;a<n;a++){
  if(gcd(a,n)!==1)continue;
  let r=1;while(a*r%n!==1)r++;
  const b=(a*r-1)/n,d=n-r,e=a-b;
  if(!(b*n<a*r&&e*n>a*d&&e*r-b*d===1&&gcd(b,r)===1&&gcd(e,d)===1))throw Error([a,n,r]);
  ports++;
  let bin=1n;for(let j=1;j<=r;j++)bin=bin*BigInt(n-j+1)/BigInt(j);
  if(Boolean(bin&1n)!==((r&d)===0))throw Error("parity");
  if((r&d)===0){taps++;if(r<d)edges.push([r,d]);}
 }
 edges.sort((a,b)=>a[0]-b[0]);A.push([n,ports,taps,edges]);
}
if(A.map(a=>a[1]).reduce((a,b)=>a+b,0)!==199)throw Error("ports");
if(A.filter(([n,v,h])=>v&&h===v).map(x=>x[0]).join()!=="3,7,15")throw Error("carry-free shells");
if(A[24][3].map(x=>x.join("+")).join()!=="1+24,8+17,9+16")throw Error("25");

```
