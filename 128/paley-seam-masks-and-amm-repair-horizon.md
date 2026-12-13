# 128: Paley seam masks and AMM repair horizon

- [Paley seams in the seminar](https://app.slack.com/archives/C0CR5PHT4LR/p1797180997472179?thread_ts=1797177670.859569&cid=C0CR5PHT4LR): two seven-label blocks have exactly 128 translation-invariant seams, one bit for each displacement mod 7.
- [Earlier AMM 12592 horizon](https://github.com/eliottcassidy2000/math/blob/f16281faad9c430dd66f9fc121fedc9c39c9dfd8/04-computation/amm12592_r128_repairL_boxeph.py): a separate banded attractor repair implementation uses horizon R=128 and fills rows from a checkpoint through row 127.

The first is a mask count; the second is a chosen finite horizon for a different repair problem. This is an archive cross-reference, not a mathematical equivalence or a claim of optimality for the horizon.
