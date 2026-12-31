# 16639: a contact-type census vs one uncovered Hamilton target

[Fixed-transposition proof](https://github.com/eliottcassidy2000/each-problem/commit/518616c15a8e1f30582c16999595ae9a1d64b9aa). The number of tested hyperedge patterns at arities r=2,…,10 is exactly

    Σ_r Σ_{t=0}^{r−2} binom(r−2,t) Σ_{b=1,2} binom(r−t−b+2,2) = 16639.

Choose the t named spectators, count b moved vertices (the two choices for a lone moved vertex are symmetric), then distribute the other r−t−b sites over three spare types. This is a test count, not the operation budget.

[Earlier pair-line census](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/chanpak_pair_line_census_20261115/bank_cover.out#L1-L6). The value 16639 lies between 16589 and 16661 on **both** lists of omissions, without and after direct H. It is a target left out by that particular finite bank, not a proof that no tournament realizes it.

A total number of checks and a single missed value agree here only as integers.
