# Armstrong count sequence: prime-rank and radix cross-references

Count positive digit-power fixed points of Winter's bases 2 through 16. [Primary table](https://deimel.org/rec_math/dik2.htm); [exact replay, census, factorization, and the separate proofs](https://github.com/eliottcassidy2000/math/blob/fb4f3e62a9293928c8e914518e0cbdda699c3715/research/ramanujan-armstrong-carry-obstruction-and-hardy-littlewood-erasure.md). The count at base 15 is 202; 203 includes zero under a convention that would also change all other rows. The last row is shown separately to track the supplied number, not as a positive count.

| Number | π(number) |
|---:|---:|
| 1 | 0 |
| 5 | 3 |
| 11 | 5 |
| 17 | 7 |
| 30 | 10 |
| 59 | 17 |
| 62 | 18 |
| 58 | 16 |
| 88 | 23 |
| 134 | 32 |
| 87 | 23 |
| 201 | 46 |
| 103 | 27 |
| 202 | 46 |
| 293 | 62 |
| 203 | 46 |

- **The base-doubling hit:** the base-16 total (293) is prime and is the **62nd prime**, matching the base-8 total (62). Direct prime-rank replay checks primality by trial division through the square root and counts primes through each supplied number. This is an exact coincidence, not a general radix law: the base-14 total 103 is the 27th prime, not the base-7 total 59, and most totals on doubled bases are composite.
- The low-rank links include π(11)=5 and π(59)=17. Here 17 is also an actual Armstrong number in bases 3 and 13, and is the squared Euclidean coordinate in 293=17²+2². The [13–293 archived splice](https://github.com/eliottcassidy2000/math/commit/7f44f31319a6a665aabd7352a5d2e5fc6d8ecd78) further has 293=21·13+20. None of these equalities asserts a prime-pair density.
- Keep **written digits** and **decimal values** apart: 103 and 203 are fixed as numeral strings in bases 5 and 4, representing 28 and 35. In decimal notation the actual sequence values 5, 17, 62, and 134 do appear as multidigit fixed points somewhere in Winter's bases. See the linked table for each exact radix.
