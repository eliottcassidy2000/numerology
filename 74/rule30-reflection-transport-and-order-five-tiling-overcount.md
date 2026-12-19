# 74: row-nine reflection cost and a metagraph overcount

**Exact Rule 30 occurrence.** At the first crossing of the actual Rule 30 and reflected Rule 86 singleton rank profiles, [Littlewood's published row-nine calculation](https://github.com/eliottcassidy2000/abstract-structures/blob/60dedbba1953b020d4b5e392bdf436c6d51ec134/abstract-concepts/rule30-reflection-rank-crossing-and-gilbreath-144-carry-toll.md) gives displacements 0,0,1,−2,−4,−4,−4,−4,−2,1,0,0. Sorted matching minimizes squared displacement on a line; the exact cost is 2·1²+2·2²+4·4²=**74**. This uses the two actual orbits, not application of two different rules to the same row.

**Independent archive occurrence, not a correct tiling total.** The [older order-five metagraph script](https://github.com/eliottcassidy2000/math/blob/30a25eab132c0f239f1fe77cfb659a52b9a01acf/04-computation/merged_tiling_counts_s202.py) displays **74** in a manual merged sum and flags 74 versus 64. Directly orienting the six free chords off a fixed Hamilton path gives 64 tiles. Canonicalizing under relabelling and then grouping by converse, the correct sorted merged masses are **1,1,2,3,5,9,9,10,11,13**. The table giving 74 contains an extra 10 bucket. Converse grouping combines two disjoint fibers into one bucket without changing total mass. The numerical echo is between an exact cost and a tabulation error; there is no transport equivalence.

**Another genuine archive occurrence.** In the [strong two-Hamilton-cycle tournament classification](https://github.com/eliottcassidy2000/math/blob/30a25eab132c0f239f1fe77cfb659a52b9a01acf/session197/lowcycle/BRIDGE_TWO.md), **74** is the first order guaranteed by the cited order bound to have no bridge-free residual cases: those have order at most 73. The archived tail generating function counts a different mathematical object altogether; this is a threshold, not the claim that an atom of order 73 exists.

## Independent replay of the first two calculations

~~~js

function occ(rule,t){const n=4*t+1,c=2*t;let r=new Uint8Array(n);r[c]=1;
 for(let q=0;q<t;q++){let v=new Uint8Array(n);for(let i=1;i<n-1;i++)v[i]=rule>>(4*r[i-1]+2*r[i]+r[i+1])&1;r=v;}
 return [...r.keys()].filter(i=>r[i]).map(i=>i-c);
}
const a=occ(30,9),b=occ(86,9),v=a.map((x,i)=>x-b[i]);
if(v.reduce((s,x)=>s+x*x,0)!==74)throw Error("transport");
function perms(x){return x.length?x.flatMap(a=>perms(x.filter(b=>b!==a)).map(p=>[a,...p])):[[]];}
const n=5,P=perms([0,1,2,3,4]),ch=Array.from({length:n},(_,i)=>Array.from({length:n-i-2<0?0:n-i-2},(_,j)=>[i,i+j+2])).flat();
function key(A){let min=Infinity;for(const p of P){let z=0;for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)z=2*z+A[p[i]][p[j]];if(z<min)min=z;}return min;}
const counts=new Map(),pairs=new Map();
for(let m=0;m<64;m++){
 const A=Array.from({length:n},()=>new Uint8Array(n));
 for(let j=0;j<n-1;j++)A[j][j+1]=1;
 ch.forEach(([i,j],k)=>A[m>>k&1?i:j][m>>k&1?j:i]=1);
 const z=key(A), w=key(A.map((row,i)=>row.map((_,j)=>A[j][i])));
 counts.set(z,(counts.get(z)??0)+1);pairs.set(z,w);
}
const distinct=[...counts].map(([z,c])=>[z,c,pairs.get(z)]);
const merged=distinct.filter(([z,,w])=>z<=w).map(([z,c,w])=>c+(z===w?0:counts.get(w))).sort((a,b)=>a-b);
if(merged.reduce((s,x)=>s+x,0)!==64)throw Error("real mass not preserved");
console.log({v,distinct,merged});
~~~
