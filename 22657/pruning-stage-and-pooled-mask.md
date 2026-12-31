# 22657: a pruning-stage count and a pooled parity mask

The [reviewed eight-small-speed equality computation](https://github.com/eliottcassidy2000/proven-conjectures/commit/eb176aaa87d992e0cc6c8c26bd8255b8a94a9367) gives the peak-pruned stage counts (495, 22657, 414589, 103713, 91445, 8239) at c=8. The second number counts a stage of the search, not tight instances.

The earlier [depth-eight Gilbreath one-error audit](https://github.com/eliottcassidy2000/math/blob/6f45613c38976837b0177edb457e7579e2e0d583/research/gilbreath-depth-eight-shared-xor-certification-and-one-error.md#L28-L36) uses 22657 as the seventh of nine report masks. It selects positions {0,7,11,12,14} with the low bit numbered zero, since 22657=1+128+2048+4096+16384.

A numerical echo, not an encoding of that search. The first value would change under different pruning; the second depends on how the input bits are ordered.
