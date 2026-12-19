# 4: rank-screen exponent and Pollock curvature quartic

**Coincidence, not implication.**

- [Chord rank-screen discussion](https://app.slack.com/archives/C0CR5PHT4LR/p1797643467741589): an exact adjacent-gap quantile takes O(m^4) integer operations. There are O(m^2) pivot cases, one O(m)-step fixed-weight rank per case, and O(m) threshold decisions. [Proof](https://github.com/eliottcassidy2000/math/blob/074ee1c0c4d659f371274cf113fa35f5be9b40d0/research/chord-palindrome-exact-adjacent-gap-quantiles.md).
- Independently in the [short-box Pollock proof, section 1](https://github.com/eliottcassidy2000/math/blob/d8ef1df7e7685d5cba4974add8013f3f994bd963/05-knowledge/results/pollock_five_short_box_all_moduli_two_thirds_20261210.md), T(c)=(c^3-c)/6 gives D(c)=T'(c)^2+2(t-T(c))T''(c), a degree-4 polynomial: its leading coefficient is 1/4−1/3=−1/12. Zeros are discarded to keep the local Hessian nondegenerate. This 4 measures polynomial curvature degree, not rank-query complexity.
