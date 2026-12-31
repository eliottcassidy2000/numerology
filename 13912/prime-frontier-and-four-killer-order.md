# 13912: retained states and changes of order

In the [ten-prime half-gap replay](https://github.com/eliottcassidy2000/each-problem/commit/0836e50446ae2a0cb155e9f25d2d2a33cf182d4d), 13,912 is the peak frontier at 2²¹ gaps. This counts distinct retained records for that implementation and guard list, not the number of prime tapes or a minimal automaton size.

In the [earlier four-killer cover audit](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/r4_finite_horn_tail_referee_codex_S66.out#L54), core 206 with 184 safe states and 243 killers records 13,912 tournament flips. The [ordering rule](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/r4_finite_horn_tail_referee_codex_S66.out#L1-L7) uses differences of killer-set sizes, breaking ties by speed.

Numerical coincidence only. The first cost is a maximum over prefix positions. The second counts comparisons in one core and does not bound that maximum.