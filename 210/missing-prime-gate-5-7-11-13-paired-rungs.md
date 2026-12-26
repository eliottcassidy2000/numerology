# The 210 gate: 5/7, 11/13 and shared primorial clocks

The [all-order canonical runner theorem](https://github.com/eliottcassidy2000/each-problem/commit/e23ac2adaea5b494491f773d9ce5cb0f088f9363) supplies an exact structural relationship (not just matching integers). Put q=N−1 and p the first prime not dividing q. For the N-speed set {1,…,q−1,q+1,Dq}, the maximum circle clearance is max(1/(q+2),D/(Dq+p)). The first gap is occupied exactly when 3D/2<p<2D.

| q | first missing prime p | allowed D in first gap |
|---:|---:|---:|
|24|5|3|
|35|2|none|
|42|5|3|
|48|5|3|
|60|7|4|
|64|3|none|
|105|2|none|
|210|11|6,7|

The 210 versus 105 transition is an exact prime-coordinate signal. Doubling 105 fills the missing prime 2 and makes all of 2,3,5,7 divide q, so the next gate is 11. The first-gap values are 6/1271 and 7/1481 for N=211; the latter is not a slack-one rung. Similarly doubling 24 to 48 leaves the same first missing prime because no new prime factor is acquired. The older [CRT product-clock card](https://github.com/eliottcassidy2000/numerology/commit/92cf1326ed9ca6ad8eb547f0a5430ea4a306695a) also treats 105 and 210, but there the speed counter is a different quantity.

For p=6k±1 prime, precisely k integers D satisfy the gate. Thus 5 and 7 each give one, 11 and 13 each give two, 17 and 19 each give three. This exact count is a lattice interval identity; it holds when either prime is present, not an assertion that twin primes exist for every k. At the 210 carrier, 11 is forced as the first missed prime and 6,7 are the two allowable multipliers. The archive's 60 group-count and 120=5! correspondences remain numerical echoes: the present mechanism is explicitly Farey determinant and coprimality. Neither degree-57 Moore, Fermat-prime finiteness, nor Collatz is implied.

Historical S59b: [graded gate conjecture](https://github.com/eliottcassidy2000/math/commit/5b4ab97be70bba7a9b2f1231fb053a1770972221); later S59c [primorial cascade](https://github.com/eliottcassidy2000/math/commit/5f29de7c0f9c7ad1f0f107ad5d56122f53becb8a). Current theorem proves the canonical all-order mechanism and includes the non-slack-one values. Arbitrary replacement families remain separate.
