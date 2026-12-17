# 24 + 24 + 96: an exact Hurwitz-shell repair through degree eleven

The [two-shell calculation](https://github.com/eliottcassidy2000/numerology/blob/234a43448863fc23d2b70e729bbc5192101a626d/24/hurwitz-24-dual-shell-unique-spherical-seven-cubature.md) gives the 48-site degree-seven rule and rules out degree eight on those sites. Keep both 24-cells, add one 96-site orbit, and the rule becomes exact through **degree eleven**. No rule on this 144-site carrier can reach degree twelve, even with arbitrary signed unequal weights. The 144-point strength-eleven size is classical (Schur), not a new cubature record; see the history and D₄ shells in [de la Harpe, Pache and Venkov](https://www.unige.ch/~laharpe/articles/10HaPaVe2006.pdf).

## Orbit, normalizations and weights

Keep the short 24 directions A={(±1,0,0,0) and permutations, (±1,±1,±1,±1)/2} and the long 24 directions B={(±1,±1,0,0)/√2 and permutations}. Add C, the signed permutations of (2,2,2,0)/√12 and (3,1,1,1)/√12, respectively 32 and 64 directions. Along with signs and permutations, the orthogonal half-Hadamard map joins these two types: (2,2,2,0) maps to (3,1,1,−1). Each of the three sets is one orbit of the generated group. Invariance can be checked on these displayed coordinates; the replay generates the orbits from one point each.

The exact total masses of A,B,C are **1/8, 1/5, 27/40**. Each mass is distributed equally within its shell. The two decisive rows are
```
          A       B       C         sphere
x₁⁶       3/32    1/16    23/288    5/64
x₁⁸       11/128  1/32    193/3456  7/128
```
Together with total mass one these rows have nonzero determinant and give the displayed masses. The replay checks all 126 even-exponent tuples of total exponent at most ten; all remaining monomials through eleven vanish by sign symmetry. This is a weighted formula, not a claim that the equally weighted union is an 11-design.

## Obstruction on the very same sites

If any signed, unequal rule on these sites were exact through degree twelve, averaging it over the site-preserving group would retain exactness and give the same forced orbit masses. But x₁¹² then has moment 1189/36864, whereas the sphere's moment is 33/1024=1188/36864. The excess is **exactly 1/36864**. Changing the weights alone cannot remove it; the available directions must change.

Here 144 is not merely 12²: it is 24+24+(32+64), with the two parts of the last parenthesis inseparable under the half-Hadamard symmetry. The two Mondrian contact parity checks are a contrast, not an equivalence: adding sums of the old incidence rows does not enlarge their span, while adding a geometric orbit changes the available evaluations.

## BigInt moment replay

```js
function orbit(v){const g=[v.map(x=>2*x)],seen=new Set([g[0].join(',')]);for(let i=0;i<g.length;i++){let x=g[i];let H=[x[0]+x[1]+x[2]+x[3],x[0]+x[1]-x[2]-x[3],x[0]-x[1]+x[2]-x[3],x[0]-x[1]-x[2]+x[3]].map(y=>y/2),n=[H];for(let j=0;j<4;j++){let z=x.slice();z[j]*=-1;n.push(z);if(j<3){z=x.slice();[z[j],z[j+1]]=[z[j+1],z[j]];n.push(z);}}for(const y of n)if(!seen.has(y.join(','))){seen.add(y.join(','));g.push(y);}}return g;}

const gcd=(a,b)=>b?gcd(b,a%b):a;
const Q=(a,b)=>{let d=gcd(a<0n?-a:a,b);return[a/d,b/d];};
const add=([a,b],[c,d])=>Q(a*d+b*c,b*d);
const mul=([a,b],[c,d])=>Q(a*c,b*d);
const O=[orbit([1,0,0,0]),orbit([1,1,0,0]),orbit([1,1,1,0])],W=[[1n,8n],[1n,5n],[27n,40n]];
function mom(O,e){const N=BigInt(O[0].reduce((s,x)=>s+x*x,0)),n=e.reduce((a,b)=>a+b,0);let a=0n;for(const x of O)a+=x.reduce((r,v,i)=>r*BigInt(v)**BigInt(2*e[i]),1n);return Q(a,BigInt(O.length)*N**BigInt(n));}
function sphere(e){let n=e.reduce((a,b)=>a+b,0),a=1n,b=1n;for(let k of e)for(let i=1;i<=k;i++)a*=BigInt(2*i-1);for(let i=0;i<n;i++)b*=BigInt(4+2*i);return Q(a,b);}
const total=e=>O.map(q=>mom(q,e)).reduce((s,r,i)=>add(s,mul(r,W[i])),[0n,1n]);
const e0=[3,0,0,0],e1=[4,0,0,0],e2=[6,0,0,0];
const count=O.map(o=>o.length);if(String(count)!=='24,24,96')throw Error('sizes');
let checked=0;
for(let a=0;a<=5;a++)for(let b=0;b<=5-a;b++)for(let c=0;c<=5-a-b;c++)for(let d=0;d<=5-a-b-c;d++){
 let e=[a,b,c,d];if(String(total(e))!==String(sphere(e)))throw Error('moment '+e);checked++;
}
if(checked!==126||String(total(e2))!=='1189,36864'||String(sphere(e2))!=='33,1024')throw Error('audit');

```
