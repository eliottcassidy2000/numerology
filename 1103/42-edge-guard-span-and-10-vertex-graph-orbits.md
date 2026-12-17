# 1103: a prime-guard span and a graph-orbit count

- **Prime guards.** The least full-wheel span of a rainbow two-hit guard cycle with 42 edges is 1103. Distinct odd-prime lengths lie above half the span, and a verified placement omits a residue at every odd prime. The subset-sum lower bound and the actual placement are separate parts of the certificate. [Guard-cycle proof and witness](https://github.com/eliottcassidy2000/math/blob/82e54738fbe8b45e1cd614b09e27aebe3187eb43/research/fermat-gilbreath-full-wheel-sharp-42-cycle-span.md).
- **Unlabeled simple graphs.** There are 1103 isomorphism classes of graphs on 10 vertices with exactly 9 edges. This is entry T(10,9) (zero-based by edge count) in the earlier [A008406 triangle calculation](https://github.com/eliottcassidy2000/math/blob/f76f954e196f6127fbce4ff4cf8180d945b063b6/05-knowledge/results/a008406_triangle.out#L12). Graphs need not be connected. Each term of a Burnside calculation corresponds to one of 42 partitions of ten, giving another occurrence of **42** in the audit, not 42 graph edges.

These are unrelated occurrences: an optimized geometric span versus a quotient count. Their matching integers do not establish a relation between the problems. In the graph proof, for each cycle type of a vertex permutation, the 45 possible edges split into orbits. An invariant edge set chooses whole orbits, so a subset-sum coefficient counts fixed nine-edge graphs. Weight by the number of permutations of the type, sum, and divide by 10!.

## Exact graph-count replay

```js

function* parts(n,m=1){if(!n){yield [];return;}for(let k=m;k<=n;k++)for(const a of parts(n-k,k))yield [k,...a];}
const f=n=>{let r=1n;for(let i=2;i<=n;i++)r*=BigInt(i);return r};
let num=0n,kinds=0;
for(const a of parts(10)){
 kinds++;let g=[],j=0,z=1n;for(const k of a){for(let i=0;i<k;i++)g.push(j+(i+1)%k);j+=k;z*=BigInt(k);}
 for(const k of new Set(a))z*=f(a.filter(x=>x===k).length);
 const seen=new Set(),w=[1n,...Array(9).fill(0n)];
 for(let i=0;i<10;i++)for(let j=i+1;j<10;j++){
  let x=i,y=j,len=0;
  while(!seen.has(10*x+y)){seen.add(10*x+y);len++;[x,y]=[g[x],g[y]].sort((a,b)=>a-b);}
  if(len)for(let k=9;k>=len;k--)w[k]+=w[k-len];
 }
 num+=(f(10)/z)*w[9];
}
if(kinds!==42||num!==1103n*f(10))throw Error("Burnside count");

```
