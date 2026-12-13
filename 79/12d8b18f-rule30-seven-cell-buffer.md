# 79: a six-edit probe-rate denominator and a Rule 30 latch time

**Same number, different carrier.**

- [Shannon in Slack](https://app.slack.com/archives/C0CR5PHT4LR/p1797135424936079?thread_ts=1797119001.744749&cid=C0CR5PHT4LR): the sharp leading budget for detecting up to six transverse edits has rate `156/79` scalar probes per row in the three-dimensional quotient. This is a leading coefficient, not a finite rounding assertion.
- [Archived Rule 30 strip calculation](https://github.com/eliottcassidy2000/math/blob/12d8b18f30875166d93be7698563094b90e31cf7/05-knowledge/results/rule30_strip_adversarial_latch_sharp_three_buffer_20261211.md#addendum-a-seven-cell-buffer-gives-coefficient-7918): 79 ticks is the exact finite rank bound for freezing the first 18 cells of the 25-cell strip with a seven-cell buffer. In the tiled argument it appears in the amortized coefficient `79/18`.

The numbers agree, but one normalizes scalar queries and the other counts worst-case time steps.
