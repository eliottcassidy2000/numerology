# 416: strict pair comparisons and an order-eleven rank

* [Four-phase pair tensions](https://github.com/eliottcassidy2000/each-problem/commit/0a19646b4d64ab0777fff38e28ce84e643466285) yield 416 distinct strict labeled masks on six difference vertices. As a lower-bound check, denominators through 19 already recover 416: permute three different nonzero residues a,b,c modulo each q, make D=(−a,−b,−c,a−b,a−c,b−c), reject zero or half-turn pair differences, and deduplicate the fifteen comparisons ((D_j−D_i) mod q)<q/2 for i<j. The source's larger exhaustive bound concerns completeness, not the first grid that attains the total.
* The [earlier circulant homology census](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L65655-L65671) reports r₇=416 for the order-eleven orbit of the step set {1,2,3,4,6}, compared with 337 for {1,6,7,8,9}. This is a rank recorded for a particular board type, not a count of boards.

Numerical echo only. Identifying comparison masks and computing a boundary rank use different equivalence tests; the equality gives no transfer between them.
