# 495: first surviving moment versus a runner gap denominator

* In the [two-term Laurent transfer](https://github.com/eliottcassidy2000/each-problem/commit/37bae195f1feb4b090f862bdb4c0493c0c5e56ca), the first nonzero positive constant term of a power of $x^{-5}+x^6$ in characteristic two is at exponent 495. Balance requires exponent $11l$; its binomial coefficient is odd exactly if the binary expansions of $5l$ and $6l$ have disjoint support. A short replay: `[11*l for l in range(1,46) if (5*l & 6*l)==0] == [495]`.
* [Session 377](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L59811-L59818) records $1/495$ as the best positive gap left by its one-gate interval-cover candidates for fourteen speeds at n=15. This is a finite search report, not an extremal claim for all speed sets.

Numerical echo only. A least power passing a binary carry test is not a denominator bound for a rational endpoint.
