# 60, 19, 120, 35: the exact missed-modulus equality demand

[Oriented missed-modulus theorem](https://github.com/eliottcassidy2000/each-problem/commit/52391af28d3dd674435040d8cf89c4e65e68a16f) exposes a real equality obstruction. If an integer-speed family contains no multiple of k, every unit phase a/k attains at least 1/k. If the global maximum is exactly 1/k, each of those phases must be a local pinch with *both* signs of the nearest residue. Therefore every unit residue occurs. For composite k, each distinct maximal proper divisor k/p also has to divide a speed, and these require separate nonunit speeds (two such divisors have LCM k). This proves the necessary speed budget phi(k)+omega(k) at equality.

Concrete values:

| k | units phi(k) | extra maximal proper divisor slots | required total |
|---|---:|---:|---:|
| 21 | 12 | 2 | 14 |
| 24 | 8 | 2 | 10 |
| 42 | 12 | 3 | 15 |
| 60 | 16 | 3 | 19 |
| 120 | 32 | 3 | 35 |

At 60 the separate nonunit marks are gcd30,20,12; at120 they are60,40,24. At 42 the three are21,14,6. Thus the 21→42 doubling keeps the unit count12 but requires another prime slot, increasing the equality demand 14→15. The 60→120 doubling changes the 16-unit layer into32 while keeping three prime slots, making the required count rise 19→35. These are actual arithmetic budgets, not mere numeral matches to the historical n=19, 35, 60 or group order ideas. They are necessary at equality, not sufficient, and do not prove general Lonely Runner or any prime-run conjecture.
