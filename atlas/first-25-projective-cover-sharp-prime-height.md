# The first-25 lattice cover stops at prime 5

The [saturated-lattice projective-cover criterion](https://github.com/eliottcassidy2000/math/blob/3b8be3d85e4764459f2682343ae84197d0aa532d/research/first-25-farey-saturated-lattice-projective-cover.md) makes primitive gluing fail at p when the marked columns cover all p+1 directions in P¹(F_p) in their common saturated chart, and the attempted embedding has determinant scale divisible by p. How large must the biggest *physical* determinant be?

| p | Smallest possible largest chart determinant D | Smallest possible largest physical label pD |
|--:|--:|--:|
| 3 | 2 | 6 |
| 5 | 3 | 15 |
| 7 | 5 | 35 |
| 11 | 8 | 88 |
| 13 | 11 | 143 |

Thus the prime-5 six-view obstruction really is the last odd-prime cover obstruction available using only labels 1 through 25. At prime 7 the first eight-view example needs label 35. A minimal chart is the coordinate basis together with (-1,1),(-2,1),(-3,1),(-4,1),(-5,1),(-5,2). All columns are primitive and use all eight projective directions. Any proper subset leaves a direction available; choose that as the kernel of a determinant-7 embedding. This is a scale threshold for this specific obstruction, not a claim that every smaller family glues under every constraint.

## Exact bounded search

Choose any two occupied projective directions. An integral unimodular basis change sends their columns to (g,0) and (a,b) with g,b>0, 0≤a<b; the last reduction is an integral shear, and signs of individual rays do not matter. Their determinant implies gb≤D. Any other candidate obeys |gy|≤D and |ay−bx|≤D, so the box is finite; search one candidate in each missing residue direction and retain only pairs with determinant at most D. This argument even allows imprimitive chart vectors in the lower bounds; the witnesses at the displayed minima are primitive and include a basis. For primes ≥17 in the first-25 table check only D=1; for primes 11 and 13 only D≤2 is relevant to that cutoff.

```js
function leastWitness(p,D){const md=n=>(n%p+p)%p,det=([a,b],[c,d])=>a*d-b*c;const I=Array.from({length:p},(_,a)=>Array.from({length:p},(_,x)=>x).find(x=>md(a*x)===1)??0);const line=([x,y])=>md(x)?md(y*I[md(x)]):md(y)?p:-1;
for(let g=1;g<=D;g++)for(let b=1;b<=Math.floor(D/g);b++)for(let a=0;a<b;a++){
 let u=[g,0],v=[a,b],ul=line(u),vl=line(v);if(ul<0||vl<0||ul===vl)continue;
 let rows=Array.from({length:p+1},()=>[]);for(let y=-Math.floor(D/g);y<=Math.floor(D/g);y++)for(let x=Math.ceil((a*y-D)/b);x<=Math.floor((a*y+D)/b);x++){if(y<0||(!y&&x<0))continue;let l=line([x,y]);if(l>=0&&l!==ul&&l!==vl)rows[l].push([x,y]);}
 let slots=rows.filter((r,i)=>i!==ul&&i!==vl).sort((a,b)=>a.length-b.length);
 function dfs(i,W){if(i===slots.length)return W;for(let w of slots[i])if(W.every(z=>Math.abs(det(w,z))<=D)){let h=dfs(i+1,[...W,w]);if(h)return h}}
 let h=dfs(0,[u,v]);if(h)return h;
}}
for(const [p,D] of [[3,2],[5,3],[7,5],[11,8],[13,11]]){
 const W=leastWitness(p,D);
 if(leastWitness(p,D-1)||!W) throw Error([p,D]);
 const gcd=(a,b)=>b?gcd(b,a%b):a;
 if(W.some(([a,b])=>gcd(Math.abs(a),Math.abs(b))!==1))throw Error(W);
}
for(const p of [7,11,13,17,19,23])
 if(leastWitness(p,Math.floor(25/p)))throw Error(p);
```

The links to 6 and 15 from the first-25 atlas are literal: they are the sharp largest labels for two successive odd primes, not just two appearances of the same integers. The 35 threshold is a way to distinguish the eight-view p=7 obstruction from the archived eight tournament tilings.
