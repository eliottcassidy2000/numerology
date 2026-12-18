# All-length reverse Armstrong atlas for the first 15 positive radix counts

[Forward radix census](https://github.com/eliottcassidy2000/math/blob/2aa2795e4ccfb3ffb580d9a46a1ee43235e704ea/research/narcissistic-radix-counts-2-to-16-numerology-and-carry-atlas.md) and [reverse replay plus the twin triangle proof transfer](https://github.com/eliottcassidy2000/math/blob/5f76d28751ff140d22e8ba32d2abf80f328b0b66/research/hardy-littlewood-nested-prefix-ratio-power-width.md). Reverse checks were bounded by b≤N, not by the forward range 2–16. The marked term is both a number and a census value; those roles should not be merged.

| b | N | Multidigit count | Factorization of N | s(N) | Binary N | Bases in which N itself is multidigit Armstrong |
|---:|---:|---:|---|---:|---|---|
| 2 | 1 | 0 | – | 0 | 1 | none |
| 3 | 5 | 3 | 5 | 1 | 101 | 3: digits (1, 2) |
| 4 | 11 | 8 | 11 | 1 | 1011 | none |
| 5 | 17 | 13 | 17 | 1 | 10001 | 3: digits (1, 2, 2); 13: digits (1, 4) |
| 6 | 30 | 25 | 2·3·5 | 42 | 11110 | none |
| 7 | 59 | 53 | 59 | 1 | 111011 | none |
| 8 | 62 | 55 | 2·31 | 34 | 111110 | 4: digits (3, 3, 2) |
| 9 | 58 | 50 | 2·29 | 32 | 111010 | 17: digits (3, 7) |
| 10 | 88 | 79 | 2·2·2·11 | 92 | 1011000 | none |
| 11 | 134 | 124 | 2·67 | 70 | 10000110 | 7: digits (2, 5, 1) |
| 12 | 87 | 76 | 3·29 | 33 | 1010111 | none |
| 13 | 201 | 189 | 3·67 | 71 | 11001001 | none |
| 14 | 103 | 90 | 103 | 1 | 1100111 | none |
| 15 | 203 | 189 | 7·29 | 37 | 11001011 | none |
| 16 | 293 | 278 | 293 | 1 | 100100101 | 138: digits (2, 17) |

Exactly six count values return as multidigit points (five is the only same-base return). There are seven representations: four of length two and three of length three. The new length-three check adds 17=122 in base 3 and 62=332 in base 4, and completes the already known 134=251 in base 7. Thus 62's 3-mod-4 factor excludes the Gaussian two-digit chart without excluding it from the next chart. In base 4, 62=3·4²+3·4+2=3³+3³+2³. The two 2:3 factor pairs (58,87)=29(2,3) and (134,201)=67(2,3) both separate under the all-length reverse read. The aliquot return 30→42, 62→34 versus 58→32, and the equal forward multidigit counts 189 at bases 13 and 15 are separate invariants, not prime statistics.

```js
const N=[1,5,11,17,30,59,62,58,88,134,87,201,103,203,293];
const matches=[];
for (const n of N) for(let b=2;b<=n;b++){
  const d=[]; for(let x=n;x;x=Math.floor(x/b)) d.unshift(x%b);
  if(d.reduce((s,x)=>s+BigInt(x)**BigInt(d.length),0n)===BigInt(n))
    matches.push([n,b,d]);
}
if(JSON.stringify(matches)!==
 '[[5,3,[1,2]],[17,3,[1,2,2]],[17,13,[1,4]],[62,4,[3,3,2]],[58,17,[3,7]],[134,7,[2,5,1]],[293,138,[2,17]]]')
  throw Error(JSON.stringify(matches));
```



The old atlas links 1,5,11,17 to radix/prime and exact Gilbreath read budgets; 30→42 to the 20–41–42 aliquot clock; 59 to the old 59-report block and (59,61); 62→34 and 58→32 to Fibonacci and powers of two; 88 to the independent seven-vertex self-converse tournament census; 134,87,201,203 to two 2:3 factor pairs and equal truncated counts; and 103 and 293 respectively to (101,103) and the primitive triangle (285,68,293). These are archived anchors, not an inference that the two enumerations coincide.

The new structural distinctions are length, radix, and order of the marked operands. In particular the Gaussian obstruction at 62 applies only to digit length two, while 332 in base four is an exact length-three return. In the twin reduction the two reports must keep the identical late window instead of keeping only the overlap numeral.

**Base-15 correction.** The table above treats the user-supplied historical row as input. The subsequent [audited positive census](https://github.com/eliottcassidy2000/math/blob/77d61ab3255ef54a323e3265db26edf8fa24e48a/research/armstrong-carry-middle-prime-band-twin-deficit.md#term-by-term-numerical-cross-index) has 202 in base 15, not 203. The corrected entry has 188 multidigit points, factorization 2·101, aliquot sum 104, binary word 11001010, and no multidigit Armstrong return in any base. As a result the old equality of the base-13 and base-15 multidigit counts applies only to the historical row. The six all-length reverse-return values are unchanged. Including the trivial one-digit 1, the count values that are fixed in their own indexed radix are 1 and 5; five is the only same-base multidigit return.
