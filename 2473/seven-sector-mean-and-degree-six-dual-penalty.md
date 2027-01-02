# 2473: an observed numerator and a chosen one

In the [physical runner collision](https://github.com/eliottcassidy2000/each-problem/commit/75ad2c5c7c75b639d3cfa20799d5745054f44add), the two eight-speed sets including the anchor have identical mean number of missing sectors, **2473/1260**. On the common 2520-cell grid the first binomial-moment total is 4946 for both. The fourth totals are 723 and 771. This is an output of counting, not a choice of normalization.

In the earlier [degree-six matching trade test](https://github.com/eliottcassidy2000/math/blob/2960743480e8789f576084451279cef4c86e3a2a/05-knowledge/results/cassidy_six_20261229/check_six.py#L6-L26), slot 29 covers 2701 through 2750. It chooses the penalty **2473/100000** on a squared excess, then checks a strictly positive dual margin over endpoint types. Here the numerator is an input.

Numerical echo only. A sharp way to tell the roles apart is to vary the multiplier slightly. The finite strict inequalities persist on an open interval by continuity, whereas the exact discrete expectation for these same two banks cannot move.

Independent midpoint check:

```python
from math import comb
for speeds in ((1,5,6,8,10,12,18), (1,2,4,8,9,10,15)):
    assert all(2520 % (7*v) == 0 for v in speeds)
    missing = [6-len({(2*i+1)*v*7//5040 % 7 for v in speeds}-{0})
               for i in range(2520)]
    print(sum(missing), sum(comb(x,4) for x in missing))
```
