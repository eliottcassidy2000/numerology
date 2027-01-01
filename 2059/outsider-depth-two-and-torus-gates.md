# 2059: second outsider count and two agreeing gates

The [five-outsider width recursion](https://github.com/eliottcassidy2000/each-problem/commit/e88be51d93712a69b4ae2d07c12608ce181dd204) examines exactly 2059 nodes at depth two over the consecutive eight-core. This counts extensions, not candidate height (the table's largest cutoff there is 116).

In the [torus Hardy moments replay](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/04-computation/experiments/torus_hardy_moments.txt) the test index 2059 passes both angle gates, but 2059·8000=16472000 fails both. The [chain calculation](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/04-computation/experiments/torus_hardy_moments.py) explicitly compares the two depths, using 20³=8000 and 20⁴=80·2000.

Numerical echo only. The integer is a tree size in one computation and an input label in the other; the two gates provide no width certificate.
