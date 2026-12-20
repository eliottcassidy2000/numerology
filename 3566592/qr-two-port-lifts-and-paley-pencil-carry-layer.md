# 3,566,592: two-port lifts and a Paley-pencil carry layer

- [Shannon's exact four-erasure lane proof](https://github.com/eliottcassidy2000/math/blob/cc9b6ff14d807d8b2e576a1049ef19e32e971ca3/research/shannon-elliptic-four-erasure-exact-24-two-port-lift.md) tests **3,566,592** normalized linear lifts for a hypothetical 23-lane bank: three QR pivot orbits, 144 normalized unoccupied-port choices per orbit, and 8,256 occupied-port choices. Every lift has fewer than the eight eligible residual selectors needed.
- The older [Paley-pencil output](https://github.com/eliottcassidy2000/math/blob/d656933ffa98a31404353f3cbb05aeda7c9cd15b/05-knowledge/results/overnight_rank_return_20261029/prime_power_pencil.json) records **3,566,592** in skew carry layers 2 and 7 for p=7, extension degree 9. On the low layer it is the coefficient of z² in the degree-nine transfer trace. The recurrence is T₀=2, T₁=4(1+z), Tₙ=4(1+z)Tₙ₋₁−7zTₙ₋₂, which reproduces the coefficient with integer arithmetic.

Numerical echo only: the first calculation counts choices of a linear lift, and the second records a digit-carry multiplicity in a matrix ledger. The three-orbit product is not a carry recurrence.
