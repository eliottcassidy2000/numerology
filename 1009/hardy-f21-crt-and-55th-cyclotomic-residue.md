# 1009: integer CRT transfer and cyclotomic residue degree

[Exact F21 transfer](https://github.com/eliottcassidy2000/each-problem/commit/72146a999821f56048ea4b26a52cea820f3dc226) uses 1009 as third coprime modulus with 2^32 and 1000003. Their product exceeds twice a direct degree-10 path-count bound, so exact signed CRT reconstruction is certified; all 21 tested row entries match the third residue bank.

In the unrelated [Hadwiger–Nelson cyclotomic audit](https://github.com/eliottcassidy2000/math/blob/30f9f833adc69f71f5c3eb53acc86657d17fb70d/04-computation/experiments/audit_S25_hn.out), 1009≡19 mod55 has multiplicative order10, its powers contain −1, and the recorded residue-field norm construction takes q=1009^5. This uses the order of the prime in a separate conductor rather than a sufficient CRT product. Shared numeral, no equivalence or new chromatic bound.
