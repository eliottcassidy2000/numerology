# First 42 natural numbers: a square-sum, tournament and arithmetic atlas

Companion to the [shared first-42 seminar](https://app.slack.com/archives/C0CR5PHT4LR/p1797472287801869). The selected axes are exact and reproducible. An integer (n) can label a vertex cutoff, a path count, or a modulus; equal labels are not by themselves an equivalence.

| n | φ(n) | aliquot s(n) | ord₂(odd part) | square-sum E | comps | cycle rank | induced cycles | hypotenuse legs | smallest tournament order (odd targets) | archive cross-read |
|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| 1 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | – | 1 | neutral multiplicative unit |
| 2 | 1 | 1 | 1 | 0 | 2 | 0 | 0 | – | excluded by parity | first even prime |
| 3 | 2 | 1 | 2 | 1 | 2 | 0 | 0 | – | 3 | triangle; first square-sum edge 1–3 |
| 4 | 2 | 3 | 1 | 1 | 3 | 0 | 0 | – | excluded by parity | four-vertex XOR chart; first square |
| 5 | 4 | 1 | 4 | 2 | 3 | 0 | 0 | 3–4 | 4 | first Fermat prime after 3; hypotenuse 3–4–5 |
| 6 | 2 | 6 | 2 | 3 | 3 | 0 | 0 | – | excluded by parity | first perfect number; triangular |
| 7 | 6 | 1 | 3 | 4 | 3 | 0 | 0 | – | gap candidate (not seen through 6) | Fano order; first Chan–Pak gap |
| 8 | 4 | 7 | 1 | 5 | 3 | 0 | 0 | – | excluded by parity | 2³; first nontrivial cubic clock |
| 9 | 6 | 4 | 6 | 6 | 3 | 0 | 0 | – | 5 | 3²; first square above gap 7 |
| 10 | 4 | 8 | 4 | 7 | 3 | 0 | 0 | 6–8 | excluded by parity | Petersen order; triangular |
| 11 | 10 | 1 | 10 | 8 | 3 | 0 | 0 | – | 5 | first two-digit repunit prime |
| 12 | 4 | 16 | 2 | 9 | 3 | 0 | 0 | – | excluded by parity | 12 edges on cube or octahedron; dimension-ledger reciprocal sum |
| 13 | 12 | 1 | 12 | 11 | 2 | 0 | 0 | 5–12 | 5 | cyclic ternary simplex ceiling in archive; hypotenuse 5–12–13 |
| 14 | 6 | 10 | 3 | 13 | 1 | 0 | 0 | – | excluded by parity | square-sum graph first becomes connected |
| 15 | 8 | 9 | 4 | 15 | 1 | 1 | 1 | 9–12 | 5 | first odd square-sum cycle; two-point Pythagorean scaling family |
| 16 | 8 | 15 | 1 | 16 | 1 | 1 | 1 | – | excluded by parity | 4²; first nontrivial fourth power after 1 |
| 17 | 16 | 1 | 8 | 17 | 1 | 1 | 1 | 8–15 | 6 | Fermat prime; 8–15–17 |
| 18 | 6 | 21 | 6 | 18 | 1 | 1 | 1 | – | excluded by parity | dimension ledger; aliquot 21 |
| 19 | 18 | 1 | 18 | 20 | 1 | 2 | 3 | – | 6 | prime; creates first square-sum cycle rank above one |
| 20 | 8 | 22 | 4 | 22 | 1 | 3 | 4 | 12–16 | excluded by parity | aliquot 22; divisor sum 42 |
| 21 | 12 | 11 | 6 | 24 | 1 | 4 | 6 | – | gap candidate (not seen through 6) | second Chan–Pak gap; triangular/Fibonacci; Singer order q=4 |
| 22 | 10 | 14 | 10 | 26 | 1 | 5 | 12 | – | excluded by parity | twice 11; aliquot 14 |
| 23 | 22 | 1 | 11 | 28 | 1 | 6 | 19 | – | 6 | Paley/Golay length; first full square-sum path order after 17 |
| 24 | 8 | 36 | 2 | 30 | 1 | 7 | 23 | – | excluded by parity | 4!; square-sum edge count first reaches 30 here |
| 25 | 20 | 6 | 20 | 32 | 1 | 8 | 32 | 7–24; 15–20 | 6 | 5²; primitive and imprimitive hypotenuse coexist |
| 26 | 12 | 16 | 12 | 34 | 1 | 9 | 55 | 10–24 | excluded by parity | twice 13; doubled 5–12–13 hypotenuse |
| 27 | 18 | 13 | 18 | 36 | 1 | 10 | 71 | – | 6 | 3³; Paley field tower and distinct Collatz seed |
| 28 | 12 | 28 | 3 | 38 | 1 | 11 | 95 | – | excluded by parity | second perfect number; triangular |
| 29 | 28 | 1 | 28 | 40 | 1 | 12 | 129 | 20–21 | 6 | prime hypotenuse 20–21–29 and prime with doubling order 28 |
| 30 | 8 | 42 | 4 | 42 | 1 | 13 | 130 | 18–24 | excluded by parity | creates sole square-sum triangle through 42; aliquot is 42 |
| 31 | 30 | 1 | 5 | 44 | 1 | 14 | 165 | – | 6 | 2⁵−1 prime; doubling order 5 |
| 32 | 16 | 31 | 1 | 46 | 1 | 15 | 217 | – | excluded by parity | 2⁵; exact quartic nine-track minimum span |
| 33 | 20 | 15 | 10 | 49 | 1 | 17 | 314 | – | 6 | 3·11; first square-sum new vertex with three older neighbors |
| 34 | 16 | 20 | 8 | 52 | 1 | 19 | 555 | 16–30 | excluded by parity | twice 17; double the 8–15–17 hypotenuse |
| 35 | 24 | 13 | 12 | 55 | 1 | 21 | 762 | 21–28 | 7 | 5·7; first induced square-sum 21-gon |
| 36 | 12 | 55 | 6 | 57 | 1 | 22 | 937 | – | excluded by parity | 6²; dimension ledger; triangular; edge count 36 already at 27 |
| 37 | 36 | 1 | 36 | 59 | 1 | 23 | 1199 | 12–35 | 6 | prime hypotenuse 12–35–37; doubling order 36 |
| 38 | 18 | 22 | 18 | 61 | 1 | 24 | 1545 | – | excluded by parity | 2·19; unique four-prime eight-track minimum span |
| 39 | 24 | 17 | 12 | 63 | 1 | 25 | 1946 | 15–36 | gap candidate (not seen through 6) | 3·13; aliquot 17; triples the 5–12–13 hypotenuse |
| 40 | 16 | 50 | 4 | 65 | 1 | 26 | 2441 | 24–32 | excluded by parity | 8·5; first induced square-sum 23-gon |
| 41 | 40 | 1 | 20 | 68 | 1 | 28 | 3853 | 9–40 | 6 | prime hypotenuse 9–40–41; σ(20)−1; doubling order 20 |
| 42 | 12 | 54 | 6 | 71 | 1 | 30 | 5421 | – | excluded by parity | aliquot of 30; 42 edges already by vertex 30; independent 42-piece Mondrian witness |

## Three genuinely reusable bridges

1. **Odd square-sum cycles have a reversible edge-square certificate.** If the edge squares around an odd cycle are s_i, then twice the vertex x_i is the unique alternating sum s_i−s_{i+1}+⋯+s_{i+ℓ−1}. All x_i must be positive, distinct and integral, and the largest is the first order where the cycle can appear. Conversely these tests reconstruct a simple cycle. For an induced cycle also reject all nonadjacent square sums. For even lengths, the alternating sum of edge squares must vanish and the reconstruction then has one free initial vertex. This is exactly the marked odd/even signless-incidence dichotomy, not a conjectural Chan–Pak equivalence. In the 1–42 window, the first cycle is the induced pentagon 1–3–6–10–15–1. The only triangle is 6–19–30, with edge roots 5,6,7. For a triangle the same test says the three edge roots must form an acute integer triangle with even square sum, in addition to the vertex bound. The first 21-gon appears at order 35 and the first 23-gon at order 40 (induced). The [square-sum port archive](https://github.com/eliottcassidy2000/math/commit/2361591c33978a696ce91dfdc2ddbb80a8685818) retains endpoint names rather than treating these cycles as Hamilton paths.

2. **The 7,21,63 clock is an exact valuation ladder.** For j≥0, the order of 2 mod 7·3^j is 3 if j=0 and lcm(3,2·3^(j−1)) if j≥1. Indeed at 3^j, LTE gives ord 2=2·3^(j−1); combine with ord mod 7=3. The sequence begins 3,6,6,18,54,…. The plateau `21→63` does not change the doubling period; it deepens the 3-digit condition. This separates the two Chan–Pak gap candidates 7,21 from mere properties of the odd-clock covers. The [Fermat divisor-gate archive](https://github.com/eliottcassidy2000/math/commit/58c356847daa2144c95b3145c976751224ec0446) offers a different exact bridge: primitive hypotenuse directions retain all split prime factors, not a single vanishing residue.

3. **The arithmetic 42 and graph 42 have separate witnesses.** s(30)=42 comes from σ(30)=(1+2)(1+3)(1+5)=72. E at square-sum cutoff 30 is also 42, by summing the number of unordered distinct pairs with each allowed square sum. The two identities use different factorizations and we do not infer either one from the other. Contrast the proved [aliquot 20 and 42-strip rule](https://github.com/eliottcassidy2000/math/commit/aa1071ebccbd8e7498f9f559f364ed6176ae9745), the [42 octagons on the 343 clock](https://github.com/eliottcassidy2000/math/commit/5c7c02f80604e60d0145f623c6cc757cc2cddd8a), and the [four-prime quartic palette](https://github.com/eliottcassidy2000/math/commit/117c9057d2ce4202363e6a06d76404726d2fa361).

The tournament order column enumerates all labeled tournaments through six vertices by subset endpoint recurrence. Order seven is needed only for 35, witnessed by adjacency row masks [102,8,2,5,15,30,62] on labels 0–6. For 7 and 21 the table records nonoccurrence through six, not a global proof. The even exclusion is [Rédei parity, discussed in the original Hamilton-path problem](https://mathoverflow.net/questions/232751/the-number-of-hamiltonian-paths-in-a-tournament). The square-sum cycle counts are unrooted, with reversal identified, and exclude chords. For the odd part 1 the doubling clock convention is period one.

## Replay

```js

const g=(a,b)=>b?g(b,a%b):a;
function cycles(n){
 const A=Array.from({length:n+1},(_,i)=>Array.from({length:n+1},(_,j)=>j).filter(j=>i&&j&&i!==j&&Number.isInteger(Math.sqrt(i+j))));
 const H=new Map(), first={};
 function go(L,b){
  const i=L.at(-1);
  for(const j of A[i]){
   if(j<=b||L.includes(j))continue;
   if(L.slice(1,-1).some(k=>A[j].includes(k)))continue;
   if(L.length>1&&A[j].includes(b)){
    const a=L.concat(j);if(L[1]>j)continue;
    H.set(a.length,(H.get(a.length)??0)+1);
    first[a.length]??=a;
   }else go(L.concat(j),b);
  }
 }
 for(let b=1;b<=n;b++)go([b],b);
 return [Object.fromEntries(H),first];
}
function tournaments(n){
 const E=Array.from({length:n},(_,i)=>Array.from({length:n-i-1},(_,j)=>[i,i+j+1])).flat();
 const h={};for(let x=0;x<(1<<E.length);x++){
  const A=Array(n).fill(0);
  for(let i=0;i<E.length;i++){const [a,b]=E[i];if(x>>i&1)A[a]|=1<<b;else A[b]|=1<<a;}
  const V=new Uint32Array((1<<n)*n);for(let i=0;i<n;i++)V[(1<<i)*n+i]=1;
  for(let s=1;s<(1<<n);s++)for(let i=0;i<n;i++)if(V[s*n+i]){
   for(let z=A[i]&~s;z;z&=z-1){const w=z&-z,j=31-Math.clz32(w);V[(s|w)*n+j]+=V[s*n+i];}
  }
  const c=V.slice(((1<<n)-1)*n).reduce((a,b)=>a+b,0);h[c]=(h[c]??0)+1;
 }return h;
}
function row(n){
 const A=Array.from({length:n+1},(_,i)=>Array.from({length:n+1},(_,j)=>j).filter(j=>i&&j&&i!==j&&Number.isInteger(Math.sqrt(i+j))));
 const phi=Array.from({length:n},(_,i)=>i+1).filter(j=>g(j,n)===1).length;
 const ali=Array.from({length:n-1},(_,i)=>i+1).filter(j=>n%j===0).reduce((a,b)=>a+b,0);
 let odd=n;while(odd%2===0)odd/=2;
 let order=1,j=2%odd;while(j!==1%odd){j=2*j%odd;order++;}
 const seen=new Set();let c=0;
 for(let i=1;i<=n;i++)if(!seen.has(i)){c++;let Q=new Set([i]);for(let v of Q){seen.add(v);for(let w of A[v])Q.add(w);}}
 const e=A.reduce((s,a)=>s+a.length,0)/2, [cy]=cycles(n);
 const hyp=[];for(let a=1;a<n;a++)for(let b=a+1;b<n;b++)if(a*a+b*b===n*n)hyp.push([a,b]);
 return [n,phi,ali,order,e,c,e-n+c,Object.values(cy).reduce((s,z)=>s+z,0),hyp];
}
const rows=Array.from({length:42},(_,i)=>row(i+1));
if(JSON.stringify(rows.map(x=>x.slice(0,8)))!=="[[1,1,0,1,0,1,0,0],[2,1,1,1,0,2,0,0],[3,2,1,2,1,2,0,0],[4,2,3,1,1,3,0,0],[5,4,1,4,2,3,0,0],[6,2,6,2,3,3,0,0],[7,6,1,3,4,3,0,0],[8,4,7,1,5,3,0,0],[9,6,4,6,6,3,0,0],[10,4,8,4,7,3,0,0],[11,10,1,10,8,3,0,0],[12,4,16,2,9,3,0,0],[13,12,1,12,11,2,0,0],[14,6,10,3,13,1,0,0],[15,8,9,4,15,1,1,1],[16,8,15,1,16,1,1,1],[17,16,1,8,17,1,1,1],[18,6,21,6,18,1,1,1],[19,18,1,18,20,1,2,3],[20,8,22,4,22,1,3,4],[21,12,11,6,24,1,4,6],[22,10,14,10,26,1,5,12],[23,22,1,11,28,1,6,19],[24,8,36,2,30,1,7,23],[25,20,6,20,32,1,8,32],[26,12,16,12,34,1,9,55],[27,18,13,18,36,1,10,71],[28,12,28,3,38,1,11,95],[29,28,1,28,40,1,12,129],[30,8,42,4,42,1,13,130],[31,30,1,5,44,1,14,165],[32,16,31,1,46,1,15,217],[33,20,15,10,49,1,17,314],[34,16,20,8,52,1,19,555],[35,24,13,12,55,1,21,762],[36,12,55,6,57,1,22,937],[37,36,1,36,59,1,23,1199],[38,18,22,18,61,1,24,1545],[39,24,17,12,63,1,25,1946],[40,16,50,4,65,1,26,2441],[41,40,1,20,68,1,28,3853],[42,12,54,6,71,1,30,5421]]")throw Error("atlas");
if(JSON.stringify(Array.from({length:6},(_,i)=>tournaments(i+1)))!=="[{\"1\":1},{\"1\":2},{\"1\":6,\"3\":2},{\"1\":24,\"3\":16,\"5\":24},{\"1\":120,\"3\":120,\"5\":240,\"9\":240,\"11\":120,\"13\":120,\"15\":64},{\"1\":720,\"3\":960,\"5\":2160,\"9\":2960,\"11\":1440,\"13\":1440,\"15\":2208,\"17\":1440,\"19\":1440,\"23\":2880,\"25\":1440,\"27\":480,\"29\":2880,\"31\":1440,\"33\":2640,\"37\":3600,\"41\":720,\"43\":1440,\"45\":480}]")throw Error("Hamiltonian path census");
const M=[102,8,2,5,15,30,62],D=new Uint32Array(7*128);
for(let i=0;i<7;i++)D[(1<<i)*7+i]=1;
for(let s=1;s<128;s++)for(let i=0;i<7;i++)for(let z=M[i]&~s;z;z&=z-1){const x=z&-z;D[(s|x)*7+31-Math.clz32(x)]+=D[s*7+i];}
if(D.slice(127*7).reduce((a,b)=>a+b)!==35)throw Error("35");

```
