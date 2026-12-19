# 1711: all pairs of Gilbreath banks and all pairs of interval cycles

[The cap-17 bank reconfiguration](https://github.com/eliottcassidy2000/math/blob/28fc8992af9fa0bed672f0371efb45f8924c453e/research/erdos-gilbreath-two-spare-reads-connect-optimal-banks.md) checks all 1,711 unordered pairs of 59 optimum third-row read banks. Each pair has a shortest legal add/delete path using only reads from its two endpoints.

[The earlier interval-tournament conflict graph](https://github.com/eliottcassidy2000/math/blob/04645da93797ef9c008937e5f72dbe9f16bf793fd563277/05-knowledge/results/dihedral_tournament.out) at order seven also has 59 cycles, hence 1,711 unordered pairs; just 14 are disjoint in that census.

**Same counting mechanism, different relation.** Both numbers are C(59,2). In one chart a pair is tested for a route through legal check banks. In the other it is tested for disjointness of two cycles. No correspondence between the underlying families is supplied by the count.
