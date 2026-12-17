# The 24-cell's quadratic reads: exactly three extra reports for two errors

Continue the [Hurwitz three-frame observation code](https://github.com/eliottcassidy2000/numerology/blob/1674e0a9c6aa2d770c13712973cb502e37ddded2/24/hurwitz-three-frames-contact-recovery-and-mondrian-slices.md). For the twelve named antipodal lines, the set of quadratic readouts is exactly the space of twelve real numbers with equal sums on their three four-line frames. In addition to those twelve reads, allow arbitrary exact pooled linear reads of them, with arbitrary errors in either kind of read.

**Three extra pooled reports are necessary and sufficient to correct two wrong reports.** List the frames consecutively, so their lines use the labels 1–4, 5–8, and 9–12. Add the checks whose weights at label i are i, i² and i³. The resulting real linear code has minimum Hamming distance exactly 5, so it corrects two errors, four flagged erasures, or a mixture with twice the errors plus erasures at most four. It does not correct two errors and an additional erasure uniformly.

## Why the assignment uses frame order

A nonzero raw word cannot have weight one because the three frame sums are equal. Consider a raw word of support size s≤4:

- **s=2.** The two reads lie in one frame and are opposite. Each of the three moment checks is nonzero because its weights are distinct.
- **s=3.** Either all three reads lie in one frame with sum zero, or there is one in each frame with equal nonzero values. In the first case, no two additional moments can vanish along with the sum: the generalized Vandermonde on three positive distinct labels is nonsingular. This follows from Descartes' rule, since a nonzero linear combination of the three monomials has at most two positive roots. In the second case every moment is nonzero.
- **s=4.** If some frame is empty, all frame sums vanish; the zeroth moment vanishes. All three extra moments cannot also vanish by the usual Vandermonde. If all frames are present, one frame carries two reads and the other frames carry one each. If all three extra moments vanished, the null vector of the three-by-four ordered moment matrix would alternate signs. Its cofactors alternate because every three-column minor is a positive Vandermonde times the product of its labels. The singleton reads occupy opposite parity positions in the selected order, whichever frame is doubled. Their signs would therefore be opposite, contradicting equality of the frame sums.

Every nonzero complete word has weight at least 5. A pair of opposite nonzero reads in one frame achieves exactly 5. With only two added reports that same pair would give distance at most 4, whatever the pooling weights. This also shows why it is not enough to assign three distinct weights to each line without checking how they order the frames.

The sharp distance here is for a real quadratic observation problem with freely designed pooled reads. The [Mondrian named-contact obstruction](https://github.com/eliottcassidy2000/math/blob/8d07a0ab792ba3fc59f75a208ad07fe524199eb1/research/mondrian-24-sharp-named-contact-one-bit-survival.md) uses a different question and permits only physical, named contacts. There fourteen contacts are indispensable and one erasure can already make the lift decision impossible. Extra programmable moments in the 24-cell do not remove that obstruction.
