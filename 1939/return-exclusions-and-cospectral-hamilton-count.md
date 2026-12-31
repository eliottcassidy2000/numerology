# 1939: rejected return candidates and an order-nine Hamilton count

In the [two-character constant-term test](https://github.com/eliottcassidy2000/each-problem/commit/59203f1f11a534b88c7ffee2e8322dc492d7d241), sum the number of rejected positive indices j before the first carry-free addition of pj and qj in base ℓ. Taking coprime 1≤p≤q≤20 and the eight primes up to 19, skipping ℓ dividing p+q, gives 868 admissible cases. Scanning j directly reproduces Σ(j_min−1)=1939, with maximum j_min=211. Thus 1939 counts negative checks, not the largest first return.

In the older [nine-vertex cospectral comparison](https://github.com/eliottcassidy2000/math/blob/6f45613c38976837b0177edb457e7579e2e0d583/05-knowledge/results/ocf_nonspectral_n9_chain_monad.out#L12-L20), two sampled tournaments with cycle counts (211,284,257,119) at lengths six through nine have H=1939 and 1943. Here 1939 is the smaller Hamilton-path count.

A numerical echo only. A sum over exclusions is not a path count.
