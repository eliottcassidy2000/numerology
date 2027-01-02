# 11,906: search stopping point versus a marked polynomial coefficient

The [hidden-period search](https://github.com/eliottcassidy2000/each-problem/commit/eaf13961e3aa80c99a1cd316142997cd25710f63) reports 11,906 cases. The inner loop tests two indicators per eligible primitive support and the stop is after ten nontrivial period hits. Thus this counts processed tests, not distinct hidden periods or all possible inputs at the width cap.

In [the earlier selective second-return calculation](https://github.com/eliottcassidy2000/math/blob/2c26f3f557d7c87ad255a7b51a2fc8ed0537a4ba/05-knowledge/results/session321_selective_returns_and_fano_wiring_20261113/SELECTIVE_SECOND_RETURN.md), the common out-cut 2048 has cover difference $2z^2(z^2-1)R(z^2)$, with $R(T)=3648+11906T+6054T^2+940T^3+50T^4+T^5$. Here 11,906 is a coefficient **after** peeling off the common vanishing factor. For example the coefficient of $z^4$ in the original difference is $2(3648-11906)=-16516$, not 11,906.

Numerical echo only: changing search order can change the first count without changing the second.
