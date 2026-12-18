# The first 25: reading the gcd from the location of a carry

The [all-prime carry argument](https://github.com/eliottcassidy2000/abstract-structures/blob/63aba3b80c78351fbef594bf3b73d6187416c408/abstract-concepts/rule90-square-sum-exact-carry-isolation.md) shows that every positive split carries in some base dividing its total. Keep **where** it first carries instead of only whether it does. Then the marked scale recovered in the [square-sum label repairs](https://github.com/eliottcassidy2000/numerology/blob/51aa433a003f88ca7be2ec539e1252ca5316270a/atlas/first-25-square-sum-minimal-integral-label-repair.md) is read exactly.

If a+b=n and p^e exactly divides n, let k=v_p(gcd(a,b)). Among the first e carry-out bits in base p, the trace is k zeros followed by e−k ones. Before digit k both inputs are zero. If k<e, at digit k their unit digits are nonzero and sum to p, since the corresponding digit of n is zero. Once a carry is present there cannot be a zero carry-out at another zero digit of n: the incoming one makes a zero uncarried sum impossible. For k=e there is no carry in the first e positions. The low trace at all prime divisors of n therefore specifies the gcd even if neither endpoint label is given.

## Sharp read budgets through 25

Read model: a query asks for one low carry-out bit at a named base p and position <v_p(n). A fixed bank chooses all positions in advance; an adaptive prefix reader may pick the next unseen low position at any chosen prime after seeing previous answers. The total n is given, the two positive parts are distinct, and the goal is just to recover their gcd.

For unrestricted parts of a given total, feasible gcds are precisely divisors d of n with n/d≥3. In base p the largest possible valuation M_p is the largest t≤v_p(n) with n/p^t≥3. The fixed bank costs exactly Σ M_p: reading the first M_p positions is enough, and the distinct feasible gcds p^j and p^(j+1) differ in exactly one available bit, forcing every position j<M_p. Thus for Σ M_p>0 even all available bits cannot guarantee recovery from one adversarial erasure without a repeat or a pooled check. Feedback saves a read at 12, 20 and 24, and nowhere else through 25 in this model.

At **24**, four fixed bits become three adaptive reads. First test whether the gcd is even. If odd, one ternary bit separates 1 and 3. If even, the second binary bit separates {2,6} from {4,8}; the former needs a ternary bit, the latter a third binary bit. Six candidates prove optimality of three. At **25**, the sole necessary bit is the first base-5 carry, distinguishing gcd 1 from gcd 5. At the archived clock totals **144** and **1440** the exact budgets are respectively **6 fixed / 5 adaptive** and **8 fixed / 8 adaptive**. The new base and the extra binary digit do different work.

| Total | Possible gcds | Fixed bits | Adaptive prefix bits |
|---:|---|---:|---:|
| 1 | none | 0 | 0 |
| 2 | none | 0 | 0 |
| 3 | 1 | 0 | 0 |
| 4 | 1 | 0 | 0 |
| 5 | 1 | 0 | 0 |
| 6 | 1, 2 | 1 | 1 |
| 7 | 1 | 0 | 0 |
| 8 | 1, 2 | 1 | 1 |
| 9 | 1, 3 | 1 | 1 |
| 10 | 1, 2 | 1 | 1 |
| 11 | 1 | 0 | 0 |
| 12 | 1, 2, 3, 4 | 3 | 2 |
| 13 | 1 | 0 | 0 |
| 14 | 1, 2 | 1 | 1 |
| 15 | 1, 3, 5 | 2 | 2 |
| 16 | 1, 2, 4 | 2 | 2 |
| 17 | 1 | 0 | 0 |
| 18 | 1, 2, 3, 6 | 2 | 2 |
| 19 | 1 | 0 | 0 |
| 20 | 1, 2, 4, 5 | 3 | 2 |
| 21 | 1, 3, 7 | 2 | 2 |
| 22 | 1, 2 | 1 | 1 |
| 23 | 1 | 0 | 0 |
| 24 | 1, 2, 3, 4, 6, 8 | 4 | 3 |
| 25 | 1, 5 | 1 | 1 |

For actual square sums on the board [1,25], the fixed/adaptive budgets at totals 4,9,16,25,36,49 are respectively 0/0,1/1,2/2,1/1,3/3,0/0. At 36, the second binary digit and the first ternary digit are both necessary (with the first binary digit); the second ternary digit is not. This recovers the scale, not the endpoints and not a Hamilton path.

## Exact replay

```js
function v(n,p){let k=0;while(n%p===0){n/=p;k++;}return k;}
function gc(a,b){while(b)[a,b]=[b,a%b];return a;}
function solve(t,N){
 const primes=[];
 for(let p=2,n=t;p<=n;p++)if(n%p===0){primes.push(p);while(n%p===0)n/=p;}
 const d=[...new Set(Array.from({length:Math.floor((t-1)/2)},(_,i)=>i+1)
   .filter(a=>a<=N&&t-a<=N).map(a=>gc(a,t-a)))].sort((a,b)=>a-b);
 const M=primes.map(p=>Math.max(0,...d.map(k=>v(k,p))));
 let F=Infinity;
 function fixed(i,k){
   if(i===primes.length){
     const seen=new Set(d.map(g=>primes.map((p,j)=>Math.min(k[j],v(g,p))).join()));
     if(seen.size===d.length)F=Math.min(F,k.reduce((a,b)=>a+b,0));return;
   }
   for(let j=0;j<=M[i];j++)fixed(i+1,[...k,j]);
 }
 fixed(0,[]);
 function rec(D,k){
   if(D.length<2)return 0;
   let best=Infinity;
   for(let i=0;i<primes.length;i++)if(k[i]<M[i]){
     const A=[],B=[],n=k.slice();n[i]++;
     for(const x of D)(v(x,primes[i])>=n[i]?A:B).push(x);
     best=Math.min(best,1+Math.max(rec(A,n),rec(B,n)));
   }
   return best;
 }
 return [F,rec(d,primes.map(()=>0))];
}
const saving=[];
for(let j=1;j<=25;j++){const [f,a]=solve(j,25);if(f>a)saving.push(j);}
if(saving.join()!=='12,20,24'||solve(24,25).join()!=='4,3'||
   solve(144,144).join()!=='6,5'||solve(1440,1440).join()!=='8,8'||
   JSON.stringify([4,9,16,25,36,49].map(x=>solve(x,25)))!=='[[0,0],[1,1],[2,2],[1,1],[3,3],[0,0]]')
 throw Error('budget census');
```
