# 210, 211, 212, 213 — the first three-member block of this high-defect gate

[Exact high-defect single-replacement theorem](https://github.com/eliottcassidy2000/each-problem/commit/f4613ebf0e10564ea04e2401e1198cecccdebcc3): omit i>N/2 from {1,…,N}, add Di>N. If s=N−i and b is the first integer >s coprime to i, the open first gap is occupied exactly if D(s+1/2)<b<D(s+1), and the height then is D/(Di+b).

At i=210, the first available binding denominator is 11 for s=1,2,3. So the single deleted number 210 has three consecutive admissible orders, rather than the earlier isolated N≡1 mod6 band:

| N | added speed | height |
|---:|---:|---:|
|211|1260 or 1470|6/1271 or 7/1481|
|212|840|4/851|
|213|630|3/641|

The last two are noncanonical (deleted index is not N−1), unlike the first. Exact phases are 77/851 and 58/641 respectively. The gap test and maximum are proved, not finite heuristic. This gives infinite similar blocks at i=210k when 11 does not divide k. At N=423 the 3/1271 value has denominator 1271, the same denominator as 6/1271 at N211, but a different set and half the clearance.

Numerical/structural side link: the two noncanonical replacements 630 and 840 are 3·210 and 4·210, the legs of the Pythagorean triple (630,840,1050)=210·(3,4,5). Their squares sum to 1050². This exact arithmetic echo follows from the simultaneous D3 and D4 gate, but the Pythagorean hypotenuse 1050 is not implied to be a valid replacement by it. Likewise 210=2·3·5·7=2·105 is the multiple that saturates the low prime chart; the [canonical missing-prime card](https://github.com/eliottcassidy2000/numerology/commit/bccb60725c5a0c166d544c58049a9ebf3dec2a01) gives the next prime 11. No Collatz, Moore, Pollock or Fermat-prime result follows.

Original historical primitive tower: [S59c](https://github.com/eliottcassidy2000/math/commit/5f29de7c0f9c7ad1f0f107ad5d56122f53becb8a).
