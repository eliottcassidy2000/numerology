# 3234: three children per address versus a coprime dilation test

- The [negative 5–7 collar](https://github.com/eliottcassidy2000/each-problem/commit/864051f4ce85f5b2f6fac6de7747441bf68661f5) has 1078 excluded ternary residues at depth seven and 3234 at depth eight. A strict inverse multiplier can first cross only when the integer part of t log₂ 3 rises by two: the new exponent costs at least one. The floor goes from 11 to 12 here. Each marked class simply lifts to three, with no new exclusion.
- The [S69 shallow-witness test for the runner problem](https://github.com/eliottcassidy2000/math/commit/25f46c610bed6a9de38d95ba5b7adc77b9ba8fff) checks 3234 primitive pairs. The script's upper endpoint is **exclusive**, unlike the adjacent prose: 2 ≤ c ≤ 15 and 13 ≤ v < 400. Including 400 would add five pairs. Here is a direct replay of the actual range and good-dilation condition.

```python
from math import gcd
B = [(c,v) for c in range(2,16) for v in range(13,400) if gcd(c,v)==1]
assert len(B)==3234
assert all(any(gcd(a,13)==1 and c<=a*v%(13*c)<=12*c
               for a in range(1,13*c)) for c,v in B)
```

This is a numerical echo. One count is forced by the absence of a new crossing, the other depends on where a finite search stops. Neither finite count settles the parent conjecture.
