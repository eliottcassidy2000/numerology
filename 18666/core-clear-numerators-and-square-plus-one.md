# 18666: a survivor count and a square input

In the [Farey denominator compiler](https://github.com/eliottcassidy2000/each-problem/commit/2ce28cfded716a52275bb9a0830d9db438182456), 18666 counts triples (n,q,a) with 3 ≤ n ≤ 20, n+2 ≤ q ≤ 250, 1 ≤ a < q, gcd(a,q)=1 and (n+1) min(ja mod q, −ja mod q) ≥ q for every 1 ≤ j < n. Direct integer enumeration gives 18666, with both reflections counted.

In the [earlier square-plus-one list](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/infinite_birth_families_20261111/A002496_inputs_100000.tsv#L1469) the same integer is the input, not the count: the row of index 1468 gives 18666² + 1 = 348419557. Trial division through 18666 verifies primality. The finite runner count does not predict prime values of the polynomial.
