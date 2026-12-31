# 100000: a Pell replay and a divisor-map fixed-point scan

* [One-sided approximation of √2](https://github.com/eliottcassidy2000/proven-conjectures/commit/5cddace6ef817d86d4a19b9a76040445165d4522): scanning q ≤ 100000 gives 13 strict records for floor(√(2q²))/q. The last is 47321/33461. The bound is a replay cap, not a cutoff in the proof.
* [Earlier von Staudt scan](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L63219-L63222): through n = 100000 the product of primes with p−1 dividing n fixes just 1806. This bound belongs to an independent divisor search.

Both finite statements were rechecked with integer arithmetic: compare record candidates by cross products and multiply p into all multiples of p−1 for primes p ≤ 100001. The common cap is a numerical echo, not a link between the recurrences.
