# The first 25: square-sum growth and rational-boundary companions

Extension of the [first-42 cross-index](first-42-exact-arithmetic-geometric-cross-index.md) for [the rational-boundary discussion](https://app.slack.com/archives/C0CR5PHT4LR/p1797621275253039). This row index reuses the same integer n in different roles, not an assertion that one count determines another. The graph columns refer to the induced square-sum graph on 1,...,n; the last column classifies n as a *vertex* of the infinite graph after the simultaneous base-2 and base-3 carry-free restriction. Finite and infinite neighbors must not be confused.

| n | edges | components | cycle rank | 2-core vertices | spanning paths up to reversal | binary and ternary carry-free partner possible |
|---:|---:|---:|---:|---:|---:|:---|
| 1 | 0 | 1 | 0 | 0 | 1 | yes |
| 2 | 0 | 2 | 0 | 0 | 0 | no |
| 3 | 1 | 2 | 0 | 0 | 0 | no |
| 4 | 1 | 3 | 0 | 0 | 0 | yes |
| 5 | 2 | 3 | 0 | 0 | 0 | no |
| 6 | 3 | 3 | 0 | 0 | 0 | no |
| 7 | 4 | 3 | 0 | 0 | 0 | no |
| 8 | 5 | 3 | 0 | 0 | 0 | no |
| 9 | 6 | 3 | 0 | 0 | 0 | yes |
| 10 | 7 | 3 | 0 | 0 | 0 | no |
| 11 | 8 | 3 | 0 | 0 | 0 | no |
| 12 | 9 | 3 | 0 | 0 | 0 | no |
| 13 | 11 | 2 | 0 | 0 | 0 | no |
| 14 | 13 | 1 | 0 | 0 | 0 | no |
| 15 | 15 | 1 | 1 | 5 | 1 | no |
| 16 | 16 | 1 | 1 | 5 | 1 | yes |
| 17 | 17 | 1 | 1 | 5 | 1 | no |
| 18 | 18 | 1 | 1 | 5 | 0 | no |
| 19 | 20 | 1 | 2 | 8 | 0 | no |
| 20 | 22 | 1 | 3 | 19 | 0 | no |
| 21 | 24 | 1 | 4 | 20 | 0 | no |
| 22 | 26 | 1 | 5 | 21 | 0 | no |
| 23 | 28 | 1 | 6 | 22 | 3 | no |
| 24 | 30 | 1 | 7 | 23 | 0 | yes |
| 25 | 32 | 1 | 8 | 24 | 10 | yes |

### What transfers

- [Square-sum ports, the theta at 19, and the exact degree cutoff](https://github.com/eliottcassidy2000/math/blob/ec3217ae2898e935b070f4846ea63ecf3fc72e9e/research/first-25-square-sum-seam-and-beatty-degree-threshold.md). The two paths through an abstract seam are relative-boundary data (Euler/XOR register); composition of the square reflections is an affine translation or reflection (Collatz marked tables); the exact low-degree threshold is a Beatty-type cut (compare the guarded Zeckendorf addresses).
- [Hardy's Farey/Rule 90 atlas](https://github.com/eliottcassidy2000/numerology/blob/ad625185ee630bee58e992165cc0922357c1e8d2/atlases/first-25-farey-parents-square-sums-rule90.md) and [the all-prime carry classification](https://github.com/eliottcassidy2000/abstract-structures/blob/63aba3b80c78351fbef594bf3b73d6187416c408/abstract-concepts/rule90-square-sum-exact-carry-isolation.md). Exact CRT of a fixed bank is different from asking for every prime base, which no positive split can satisfy.
- [Weil’s coprime cycle quotient](https://github.com/eliottcassidy2000/numerology/blob/4832c19a7927ce0d31881c10f9bfd24a140079d5/atlases/first-25-farey-square-sum-cycle-defect.md) keeps the named gcd to recover cycles, while the [one-erasure edge bank](https://github.com/eliottcassidy2000/math/blob/667ba17ace680eb0885d6fe569db801c185c1a99/research/first-25-square-sum-path-one-erasure-bank.md) asks how much of an already valid path can be recovered. These are different reconstruction questions.
