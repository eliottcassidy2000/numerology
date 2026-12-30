# 291: a strict inverse-tree budget and an exact number of labeled score vectors

In the [seven-step inverse forest](https://github.com/eliottcassidy2000/each-problem/commit/7b6fad8c2455852bd05726387015517baa76a68b), the all-length price at exponent 63/64 for the L,B block alphabet excluding BBB is below 291 after normalization at the root. The displayed 44-block certificate gives 7794808005/(100000000−73178199) = 290.6146386… . Thus 291 is a convenient integer upper bound, not a count of inverse paths. The bound needs the common choice of lift across branches and does not cover the unrestricted 7/4 forest.

The [invariant–monoid–orbit dictionary](https://github.com/eliottcassidy2000/math/blob/0547dcce6f981ebb15b8449e688113387fca7246/01-canon/theorems/THM-1935-the-invariant-monoid-orbit-dictionary.md) gets exactly 291 outdegree **vectors** at order five, equivalently the orbits of directed triangle reversals on labeled tournaments. Here is a direct replay of the count.

~~~python
from itertools import combinations
A=set()
for c in range(2**10):
    d=[0]*5
    for i,(u,v) in enumerate(combinations(range(5),2)):
        d[(u,v)[(c>>i)&1]]+=1
    A.add(tuple(d))
assert len(A)==291
~~~

Numerical echo only. The useful shared check is to keep the names: sorting the degrees loses the labeled orbits, while maximizing separately over lifts can combine incompatible inverse branches.
