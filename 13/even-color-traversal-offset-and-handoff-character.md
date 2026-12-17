# 13: a traversal coefficient and a cyclic handoff character

- **Abstract even-color read bank.** At singleton/pair prices 8 and 6, the exact cost is `(3n+13)d/2` at a full-block distance. The 13 comes from the extra singleton layer: the constant binary direction has zero pair sums for even n, so the optimizer uses d singleton reads and (n−1)d/4 pair reads. Expanding `8d+6(n−1)d/4` yields the coefficient. [Pinned proof](https://github.com/eliottcassidy2000/math/blob/48a8320b581045d384bba05ebd990b5f4fdb2cc8/research/even-color-closed-circuit-optimal-full-block-law.md).
- **Prescribed-expiration handoff.** The nontrivial characters of `C_13` in a blocker-word hypergraph have a lower energy bound on one exact return stratum. Here 13 indexes the cyclic phase, not a coefficient in an optimal cost. Keeping the complete terminal blocker word matters, since a fork need not have an exclusive owner. [Pinned historical source](https://github.com/eliottcassidy2000/math/blob/85a30e68a5fa7f5f91990ac1d2e05de1492ff5bf/01-canon/theorems/THM-2305-canonical-blocker-word-handoff-hypergraph.md).

These are independent occurrences. No identification of the read bank and the handoff system is claimed.
