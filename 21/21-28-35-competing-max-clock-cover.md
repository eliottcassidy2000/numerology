# 21, 28, 35: the scaled 3–4–5 geometry of two competing clocks

[All-height exact maximum-clock cover theorem](https://github.com/eliottcassidy2000/each-problem/commit/d5e6e161acd97e1107a5542d01e1a5c724ba0c13) gives a literal example. The speed set {9,12,29,44,55} has height 2/7, with all maximizing times
2/7,5/7,4/21,17/21,11/28,17/28. The three denominators are 7,21,28, and the latter two are 3×7 and4×7. Their Pythagorean hypotenuse is 35. That last number is not a maximizing clock.

The marked divisor requests at Cover_8 are 7 and8. The q7 phase is defeated by a new multiple of7. At q21 one new speed56 covers both because 21 does not divide56: fraction at time4/21 is2/3 and distance1/3>=2/7. At q28, 56 is a multiple of28, so two additional speeds are required. The largest clock gives the longer total feasibility horizon but is not the cheapest cover. The exact any-phase-preserving cutoff is 27 (max denominator minus one), and preserving all the original clocks already fails when requesting divisor7. This is an actual constrained integer extension of a physical speed set, not a numerical analogy alone.

For a general maximizing time a/q at height h, set B=max{Q|q: floor(Q/2)/Q<h}; its first fatal divisor is q/B. When h<=1/3, B=1 always; above 1/3 the odd divisors matter. Example {1,8}, height4/9, has q9 and first fatal request3, not9.

The scaled triangle 21²+28²=35² is an independent geometric identity linking the three numbers. No claim that the hypotenuse explains the maximizer or that a new LRC theorem follows.
