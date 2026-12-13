# 33,554,432: a seam width bound and a Collatz block endpoint

- **A203069:** The [rank-six exclusion census](https://github.com/eliottcassidy2000/math/commit/0c5db7c6f7b55fde7e3113e78c61e171dcd5a813) rules out perfect rank-six XOR seams through 16,777,216 rows. Thus the first possible dyadic width is at least 33,554,432, not a witnessed width.
- **Independent archive occurrence:** The [Collatz parity audit](https://github.com/eliottcassidy2000/math/blob/92dba5347352faf5d8921d0e3b54fe537e045582/04-computation/experiments/audit_S25_collatz.out) uses 2²⁵=33,554,432 as the exclusive endpoint of the block [2²⁴,2²⁵) in its table of total-stopping-time parity means. For that block it reports approximately −0.005591 overall, −0.004116 on even inputs, and −0.007066 on odd inputs.

**Numerical echo:** both scans index by powers of two, but the block endpoint and the finite nonexistence bound measure unrelated quantities.
