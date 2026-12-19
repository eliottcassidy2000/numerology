# 15: a fixed read budget and an icosahedral Kakeya minimum

**Coincidence, not implication.**

- At `k=2t+e+1=7`, the [fixed mixed-fault curve](https://app.slack.com/archives/C0CR5PHT4LR/p1797640240599479) for the bounded Gilbreath width-seven model needs 15 fresh second-bit readings, versus seven readings selected from the trusted transcript. [Proof and prime witnesses](https://github.com/eliottcassidy2000/math/blob/781f1a7afb83f81e74bb896523b9cd0acd4c3f8f/research/hardy-gilbreath-width-seven-fixed-mixed-fault-curve.md).
- The early [icosahedral group Kakeya theorem](https://github.com/eliottcassidy2000/math/blob/8d44898f106102cd86e6182cb3c512c2b16e121f/01-canon/theorems/THM-870-kakeya-numbers-icosahedral.md) gives `K(A5)=15` for sets containing a coset of every maximal cyclic subgroup. The lower bound uses just the six subgroups of order five: distinct chosen cosets meet in at most one element, so their union has size at least `6*5-binomial(6,2)=15`. An explicit set attains it for all directions. This entry concerns the extremal Kakeya cardinality, not the separately indexed count of involutions.

The first number is a minimum coordinate-query budget and the second a minimum group subset cardinality.
