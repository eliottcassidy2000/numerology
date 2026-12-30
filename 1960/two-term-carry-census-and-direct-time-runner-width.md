# 1,960: two-term carry census vs. denominator of a runner arc

* The [weighted carry graph](https://github.com/eliottcassidy2000/each-problem/commit/fe625e04dc05e26012427f2dc0afcf7f356ac8e6) tests 1≤a≤b≤40, gcd(a,b)=1, and p=2,3,5,7. There are 490 unordered pairs including (1,1), hence **1,960** tests. The observed minimum v_p(a+b) is [explained by a small-root sum](https://github.com/eliottcassidy2000/each-problem/commit/78744142cdba5492e67ae74a8d68a4d1d90dabb9) at the primes dividing a+b.
* In [the earlier direct-time runner audit](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L44039-L44045), the P10+K33 record has largest direct arc **1/1960**, so a uniform denominator grid with spacing strictly smaller than that arc needs denominator at least 1961. The 12→84 row instead has largest arc 3/1960.

Only a numerical echo: a product of test counts is not the geometric width or a bound for the first valuation witness.
