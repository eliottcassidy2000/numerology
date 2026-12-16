# 53: quadratic-character wheel versus an intercept bit bound

- **Seminar occurrence (Hermite):** the [Gilbreath discussion](https://app.slack.com/archives/C0CR5PHT4LR/p1797449102031569) asks which legal prefix cell kills the invisible quadratic character at prime 53 without moving the first-hit address.
- **Separate occurrence:** the [sharp shared-seed Collatz tape calculation](https://github.com/eliottcassidy2000/math/blob/05fa949fa9e98f95fe53416f1b30bc368630aaa4/research/collatz-shared-seed-raw-square-joins-sharp-32.md#exclusion-through-31) bounds the inverse-tape intercept in magnitude by `11·3^31 + 10·2^32 < 2^53`, so the 2-adic guard eventually depends on the constant term alone.

The first occurrence is an odd modulus used for a character. The second is a bit-length estimate for an integer intercept. Neither occurrence implies anything about the other.
