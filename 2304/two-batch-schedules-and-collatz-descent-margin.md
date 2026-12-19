# 2304: two-batch schedules and a scaled Collatz descent

[The abstract ballot rule](https://github.com/eliottcassidy2000/math/blob/f097fe13f970862d7277dce80356aaa3c023ff53/research/heraclitus-gilbreath-two-batch-ballot-and-buffer-visits.md) gives exactly 2,304 labeled schedules when the two batches have sizes three and two, precedence is enforced, capacity equals three, and there is no early return to zero. This is a model count, not a claim that a particular tape uses this abstract schedule.

[The older Collatz certificate audit](https://github.com/eliottcassidy2000/math/blob/1b503c0d0005eee6eaae6a60408ea55066bbe83c/05-knowledge/results/collatz_mod6_20260917_scaffolding_audit.out) records descent margin 2,304 for the seed 23 after three accelerated odd steps. In fact 23→35→53→5 consumes 1+1+5=7 divisions by 2, so the scaled descent is 2⁷(23−5)=2304.

**Numerical echo only.** The first counts ways to interleave distinct operations; the second compares two endpoint values after clearing halving denominators.
