# 220 as time budget versus denominator budget

* In the [stationary trit replay](https://github.com/eliottcassidy2000/each-problem/commit/e147608bfc87903264da67093a9116a253b032b4), the 12-digit wheel is run for 220 rounds. The probability of fewer than twelve occurrences of B in those rounds controls the coupling error. This is a sufficient run length, not a minimal one.
* In the [older multisieve check](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L57610-L57616), 220 is the denominator search ceiling. The two blind-LCM examples lack witnesses through denominator 14 but both admit time 2/27. This concerns specified packets, not a global bound.

Only the numeral agrees. A late rare event has a probability cost in the first model; a denominator above the search ceiling has been omitted altogether in the second.
