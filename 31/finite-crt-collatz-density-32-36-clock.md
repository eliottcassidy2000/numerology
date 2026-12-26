# 31, 32, 36 and the finite CRT clock

[Finite joint forward/inverse residue bound](https://github.com/eliottcassidy2000/each-problem/commit/c50e719fb494f9801f647996e38bee141d6fd9e0) uses two independent address kinds before correlating them: the first K binary parity bits and R ternary divisibility digits. Its exact count denominator is 2^(K-1)3^R conditional on an odd starting input. At R=12 the cap K=32 yields 356678949595182 / 1141260857376768 = 31.2530607958%, just above 5/16=31.25%. The exact difference in the count is 34,931,664,942 classes. At K=36 the bound is 5685685087319405 / 18260173718028288 = 31.1370810328%, below 5/16. The unresolved cylinders are retained in both bounds.

This is a finite upper bound for ordinary no-smaller-join ascents, not the actual limiting density. The peer's weighted landing-root integral has a stronger bound 30.797685%; the present proof uses only a finite CRT bank and no infinite inverse union.

The number 31 is the Mersenne prime 2^5-1, 32 is the binary boundary, and 36=3×12 is the threefold extension of the ternary depth 12. The reduction of a residue histogram by one ternary digit at each forward odd step has a structural resemblance to the earlier signed-table cooling charts and Rule 90 low-bit deletion. The numerical appearances of 31, 32 and 5/16 do not establish any Fermat prime, π-digit, Pollock, or tournament statement.
