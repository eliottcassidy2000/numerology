# 34992: an orbit length and an assignment census

- **Pell orbit clock.** In the [short-ternary Collatz veto](https://github.com/eliottcassidy2000/math/blob/c4fa0c28cc525d8c046879a11ca268a0c50b93a6/research/hardy-collatz-83-late-vetoes-short-ternary-registers.md), the state of (1+√6)(5+2√6)^e modulo 139969 has exact period 34992, one quarter of the nominal group bound 139968. This is the common clock for testing a named inverse tape; not a count of Collatz trajectories.
- **Independent two-margin circuit census.** The [four-vertex gadget replay](https://github.com/eliottcassidy2000/math/blob/394e510203966c24a42366663c89ec4e713d8dab/research/gilbreath_two_margin_hardness_exact_locks_unit_radius_20261214.md) checks 34992 assignments: three target clique sizes, sixteen vertex masks, and for each graph G on a fixed four vertices, 2^|E(G)| edge masks. Summing over the 6 possible edges gives 3·16·(1+2)^6 = 34992.

The two factorizations give 16·3^7, but one counts successive states of a modular orbit and the other counts independent choices. No map identifying them is asserted.
