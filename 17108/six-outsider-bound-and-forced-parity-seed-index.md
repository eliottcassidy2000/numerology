# 17108: conductor bound versus a clock seed index

The [twelve-runner cluster argument](https://github.com/eliottcassidy2000/each-problem/commit/d54123dbc3da42f028cacf8f08654b56001bdc73) reports **17108** as the largest surviving candidate for a common divisor of six speeds after its capacity and deletion-lcm screen, for a primitive bank with maximum simultaneous distance below 2/25 and the specified smaller-family input. It does not assert such a bank exists. This is a bound on a physical divisor, not a count of candidates (951).

In the [earlier Erdős 51 forced-parity bank](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/erdos51_multichannel_forced_even_deep_clock_banks_20261210.md#L31-L54), **17108** is instead the second *index* of twelve at depth 12 and T=249. Write M for the product of the first twelve listed Fermat divisors. With c₀ the positive residue of −2^(−250) mod M, put

    q=1+2^249 (c₀+17108 M),    p=2q+1.

I checked this row separately. The bit lengths are 494 and 495, respectively; 2q−1 is divisible by M, 3^((q−1)/2) ≡ −1 mod q, 2^(p−1) ≡ 1 mod p and gcd(3,p)=1. Every prime divisor of q therefore exceeds 2^249 (the order of 3 is a multiple of 2^249), and every prime divisor of p exceeds q (the order of 2 divides 2q but not 2). Both are prime. The index itself is neither of those primes.

The two uses share a residue search but not an invariant: replacing 17108 by another progression index preserves the clock congruence, not the primality certificate. No transfer of a runner extremum follows.
