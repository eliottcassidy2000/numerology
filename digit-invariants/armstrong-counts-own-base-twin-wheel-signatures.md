# Own-base twin-wheel signatures of the Armstrong tallies

Read each tally c in its own base b. The invariant gcd(c(c+2),b−1) survives every permutation of the tally's digits. It is a wheel obstruction, not an explanation of the size of the tally.

| Base | Tally | Digits | Wheel gcd |
|---:|---:|:---|---:|
| 2 | 1 | 1 | 1 |
| 3 | 5 | 1,2 | 1 |
| 4 | 11 | 2,3 | 1 |
| 5 | 17 | 3,2 | 1 |
| 6 | 30 | 5,0 | 5 |
| 7 | 59 | 1,1,3 | 1 |
| 8 | 62 | 7,6 | 1 |
| 9 | 58 | 6,4 | 8 |
| 10 | 88 | 8,8 | 9 |
| 11 | 134 | 1,1,2 | 2 |
| 12 | 87 | 7,3 | 1 |
| 13 | 201 | 1,2,6 | 3 |
| 14 | 103 | 7,5 | 1 |
| 15 | 202 | 13,7 | 2 |
| 16 | 293 | 1,2,5 | 5 |

Base 15: 202 counts the positive fixed points, while 203 includes zero. The detected obstruction changes from 2 to 7. At 59, the permutations of base-seven 113 give 59, 71 and 155: two twin starts and one composite, all passing the same mod-6 twin wheel. Independently archived: [the fifteen-term census and aliquot echoes](https://github.com/eliottcassidy2000/numerology/blob/3a500eb6cfca8c1350c9d7bbf9211e4fa87c2b59/digit-invariants/armstrong-counts-bases-2-16.md). [Proof of mixing on exact histogram fibers](https://github.com/eliottcassidy2000/math/blob/fbf4449433855ead2fcb53d17de1c1c1c9e1bd66/research/hardy-littlewood-fixed-digit-histograms-marked-crt.md).
