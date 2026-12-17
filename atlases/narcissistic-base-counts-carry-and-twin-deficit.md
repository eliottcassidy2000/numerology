# Narcissistic counts in bases 2–16: arithmetic atlas and the twin-carry distinction

For a base (b), a positive (k)-digit integer is narcissistic (Armstrong) if its value is the sum of its own digits raised to (k). The sequence in the question counts **positive** solutions by base. The entry in base 15 is **202**, not 203; 203 includes zero, which the rest of the sequence does not. The sources are [Dik Winter's complete base-2–16 tables](https://deimel.org/rec_math/dik2.htm), [the base-15 OEIS count](https://oeis.org/A161952), and [Winter's description of his census](https://deimel.org/rec_math/dik1.htm).

I parsed all 1,351 entries in Winter's tables as exact integers, recomputed each digit-power identity, checked for duplicates, and calculated the columns below. This verifies the listed entries and their statistics, not completeness independently in the large bases. A separate exhaustive digit-histogram enumeration below reproduces completeness in bases 2–6. Gap witnesses are written in their row's base; the displayed gap is an ordinary decimal integer.

| Base | Positive count | Factorization | Change | Multidigit | Two-digit | Max digits | Multidigit pairs at gap 1 | Least multidigit gap >1 (witness) |
|---:|---:|---|---:|---:|---:|---:|---:|---|
| 2 | 1 | 1 | — | 0 | 0 | 1 | 0 | — |
| 3 | 5 | 5 | 4 | 3 | 2 | 3 | 0 | 3 (`12`, `22`) |
| 4 | 11 | 11 | 6 | 8 | 0 | 4 | 1 | 6 (`131`, `203`) |
| 5 | 17 | 17 | 6 | 13 | 2 | 14 | 1 | 5 (`23`, `33`) |
| 6 | 30 | 2·3·5 | 13 | 25 | 0 | 18 | 4 | 31 (`14341`, `14432`) |
| 7 | 59 | 59 | 29 | 53 | 4 | 23 | 4 | 7 (`34`, `44`) |
| 8 | 62 | 2·31 | 3 | 55 | 2 | 29 | 4 | 32 (`24`, `64`) |
| 9 | 58 | 2·29 | -4 | 50 | 2 | 30 | 10 | 9 (`45`, `55`) |
| 10 | 88 | 2^3·11 | 30 | 79 | 0 | 39 | 8 | 36 (`371`, `407`) |
| 11 | 134 | 2·67 | 46 | 124 | 2 | 45 | 10 | 11 (`56`, `66`) |
| 12 | 87 | 3·29 | -47 | 76 | 2 | 51 | 6 | 96 (`25`, `A5`) |
| 13 | 201 | 3·67 | 114 | 189 | 6 | 61 | 12 | 13 (`67`, `77`) |
| 14 | 103 | 103 | -98 | 90 | 0 | 64 | 4 | 549 (`136`, `409`) |
| 15 | 202 | 2·101 | 99 | 188 | 2 | 67 | 10 | 15 (`78`, `88`) |
| 16 | 293 | 293 | 91 | 278 | 0 | 73 | 19 | 26 (`AA9`, `AC3`) |

There are 120 positive one-digit solutions across the 15 bases, leaving 1,231 multidigit entries, including 24 two-digit entries and 93 adjacent pairs. Those are counts **with the base attached**: the same integer in two bases gives two entries. The most populous base in this range is 16 (293), but the progression is not monotone: it drops at 9, 12, and 14; the largest drop is 201→103. Among real factorizations, 58 and 87 share 29 as 2·29 and 3·29, while 134 and 201 share 67 as 2·67 and 3·67. Treating the base-15 entry as 203 would manufacture a third multiple of 29 (7·29). The adjacent changes on either side are actually 99 and 91, not 100 and 90.

## Where earlier work connects, and where it does not

- The archive's [radix carry and tournament dictionary](https://github.com/eliottcassidy2000/math/blob/553dd1014cab558bf86b8a072a21570b11cf13b1/05-knowledge/results/radix_carry_moments_and_tournament_orbit_dictionary_20261205/README.md) gives the useful separation: the histogram proposes an integer, but its unique positional expansion must return the same histogram. The [digit cube/tournament moment register](https://github.com/eliottcassidy2000/math/blob/553dd1014cab558bf86b8a072a21570b11cf13b1/05-knowledge/results/digit_cubes_tournament_moment_register_20261208/README.md) gives concrete collisions for small sets of moments. Here a fixed histogram has at most one fixed point, not a fixed point for each rearrangement. This is also the distinction between unmarked Goldbach counts and the actual shared summand in the [three-prime route to the twin deficit](https://github.com/eliottcassidy2000/math/blob/dd4b73c8aaf385cd61943df7d343676d27ba0118/research/hardy-littlewood-twin-deficit-shared-goldbach-summand-one-residue.md).
- The [two-88s archive](https://github.com/eliottcassidy2000/math/blob/553dd1014cab558bf86b8a072a21570b11cf13b1/05-knowledge/results/blue_black_euler_means_and_two_88s_20261205/README.md) distinguishes 88 positive decimal solutions from the unrelated tournament/carry readings. Likewise 11 and 17 are exact [mask modulus thresholds](https://github.com/eliottcassidy2000/abstract-structures/blob/25beee2bd7192c4f4ef7923f9ebe991102349871/research/gilbreath-four-mask-modulus-first-three-four-read-threshold.md), and 59 is the [size of an exact modulus-20 block](https://github.com/eliottcassidy2000/math/blob/f906a8cdbb22ddf47d9b06e7f09a7bc3a340efad/research/gilbreath-mod-twenty-primitive-slope-and-optimal-bank-polytope.md). Those matches are indexing coincidences. The reusable mechanism is to keep the positions that witness the carry, rather than just the number of objects.

## Exact gap theorem: digit-power fixed points do not preserve twin gaps

In **any base**, no two multidigit narcissistic numbers have difference 2. The only multidigit pair of difference 3 in any base is (5,8), in base 3. Difference 1 inside a multidigit shell occurs exactly for the ending-0/ending-1 pair with the same prefix. Thus 93 in the table counts ending-zero entries, each of which has a forced companion, rather than an abstract guess from the total.

Here is the carry proof. Two fixed points (n,n+h) in the same (k\ge2) digit shell must see their digit-power sum change by exactly (h). Suppose (1\le h<b). Without a carry the change is at least (h^k). For (h\ge2) that is strictly more than h, and for h=1 equality holds only for a final digit 0 changing to 1. If there is a carry, write the original last digit (d), its replacement (y=d+h-b<d), and the first incremented upper digit (a\le b-2). Any intermediate reset of a digit (b-1) would lose at least ((b-1)^k), more than the gain of incrementing (a), before even counting the last digit's loss. Thus there is exactly one carry and
```
(a+1)^k − a^k = h + d^k − y^k.
```
Since (y\le d-1), the strictly increasing increment on the left forces (a\ge d). For h=1, this is impossible since d=b−1. For h=2, it forces (a=d=b-2=x), so ((x+1)^k=2x^k+2). Modulo x this gives (x=1); then (k=2), and the resulting candidate (11_3=4) is not fixed.

For h=3 and b≥4 write (x=b-3). The only cases are:
1. (d=a=x,y=0): ((x+1)^k=2x^k+3), so (x\mid2). Neither (x=1) nor (x=2) works at k≥2 (for x=2, (k=2) misses and ((3/2)^k-2-3/2^k) is positive for k≥3 and increasing).
2. (d=x,a=x+1,y=0): ((x+2)^k-(x+1)^k=x^k+3), so (x+1\mid 2+(-1)^k). The only candidate is x=2, k even; equality holds only for k=2. The candidate (32_5=17) has digit-square sum 13, not 17.
3. (d=a=b-2,y=1): the h=2 equation returns, impossible for b≥4.

Across a digit-length boundary the upper number would be (b^k+j) with (j\le h-1). For b≥4, (k\ge2), (h\le3), its new digit-power sum is at most (1+2^{k+1}<b^k). The gap-1 or gap-2 crossing likewise cannot give a fixed point in base 3; the exhaustive base-3 list ({1,2,5,8,17}) gives its one gap-3 case. Base 2 has no multidigit solution. This proves the claimed gap law.

## Exact connection to the open prime estimate

For a genuine twin start (p>b), addition of 2 has a different rule. It cannot carry from last digit (b-2), since (p+2) would be a composite multiple of b. So a carry happens exactly at the digit (b-1), and **at least j positions carry iff (p\equiv-1\pmod{b^j})**. This is precisely the position-changing rail the digit-power fixed points disallow at gap 2. On the rail (p=b^jt-1), the actual arithmetic test is simultaneous primality of (b^jt-1,b^jt+1), not a fixed point of a digit sum.

For (m=b^j), the fraction of the twin local sieve mass on that rail is exactly
```
1/ρ(m),   ρ(m)=m ∏_{ℓ|m} (1−ν(ℓ)/ℓ),  ν(2)=1, ν(ℓ)=2 for odd primes ℓ .
```
At each prime power dividing m, both marked positions survive in the selected class, and precisely (ho(m)) classes modulo m survive the primes dividing m. This gives the same factor by CRT or by the ratio of singular series of the two linear forms. For base 10 it is (1/(3·10^{j-1})); for base 6 it is (1/6^{j-1}), since all sufficiently large twin starts already satisfy (p\equiv-1\pmod6). The mixed [ordinary-prime/twin tent count](https://github.com/eliottcassidy2000/math/blob/82340f64b14cb9336c8a40cee1630eb2cfbb56ec/research/hardy-littlewood-near-diagonal-three-prime-tent-calibration.md) may be partitioned on exactly these carry rails without splitting the two marked twin positions. The local factors forecast each subcount; **proving a prime main term on those rails does not follow from digit fixed points or the aggregate digit statistics**. In particular the Armstrong set itself would be a bad twin-prime model: above its single-digit part it has zero gap-2 pairs, in every base.

## Independent small-base replay

At length k, let (c_d) be the histogram of digits. Enumerate all nonnegative histograms summing to k, compute (n=\sum c_d d^k), then require both that n is k-digit and that the digits of n return the proposed histogram. Stop when (k(b-1)^k<b^{k-1}); after the first failure the ratio (k(b-1)^k/b^{k-1}) is decreasing (its successive ratio is ((1+1/k)(b-1)/b), which is <1 when (k>b-1)). The stopping inequality cannot first hold on the nondecreasing part, since at k=1 the ratio is at least 1. Here is an exact standalone replay for bases 2–6:
```js
const expected=[1,5,11,17,30];
for(let b=2;b<=6;b++){
  const B=BigInt(b), found=[];
  for(let k=1,L=1n;BigInt(k)*(B-1n)**BigInt(k)>=L;k++,L*=B){
    const p=Array.from({length:b},(_,d)=>BigInt(d)**BigInt(k)), c=Array(b).fill(0);
    function visit(j,r,s){
      if(j<b-1){for(let a=0;a<=r;a++){c[j]=a;visit(j+1,r-a,s+BigInt(a)*p[j]);}return;}
      c[j]=r;const n=s+BigInt(r)*p[j];if(n<L||n>=L*B)return;
      const h=Array(b).fill(0);for(let z=n;z;z/=B)h[Number(z%B)]++;
      if(h.every((a,i)=>a===c[i]))found.push(n);
    }
    visit(0,k,0n);
  }
  if(found.length!==expected[b-2])throw Error(b);
}
```
