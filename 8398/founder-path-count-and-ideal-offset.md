# 8398: a rooted path count and an offset

On the [11-site regular founder](https://github.com/eliottcassidy2000/each-problem/commit/5fce0d5e49d1718ce434991a53602c886dc9f791) the number of spanning directed paths starting at vertex 0 is 8398. This public input can be checked directly (remaining-set recurrence, zero-based labels):

```python
from functools import lru_cache
u=[62,220,248,992,1480,850,1921,1825,1543,1047,47]
@lru_cache(None)
def f(i,b):
    return sum(f(j,b^(1<<j)) for j in range(11) if b&u[i]&(1<<j)) if b else 1
assert f(0,2046)==8398
```

The earlier [Gilbreath ideal aliases](https://github.com/eliottcassidy2000/math/blob/687c3017d0d196dd2b09f51bebb17da29016f407/research/gilbreath-ideal-moment-aliases-pascal-padding.md) put 8398 at index 3 of a width-seven cumulative half-gap template. Reflection in 9282 pairs it with 10166; a different quadruple matches the first three moments. The entries are offsets, not actual prime gaps.

Numerical echo. Rooting selects a particular count in the first example; retaining only low moments loses the particular site value in the second. No map between the two populations is implied.
