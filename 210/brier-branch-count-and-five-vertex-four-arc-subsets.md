# 210: exhaustive Brier tail and four-edge subsets on five vertices

* [Brier fixed-phase optimum](https://github.com/eliottcassidy2000/math/blob/38fa2ed7d7ba18f46363f742c69eea85ea4b6b20/research/brier240-fixed-template-global-nineteen-guard-optimum.md): 210 recursive calls exclude the last two old-prime deletion pairs that pass the raw capacity test. The later [direct fiber proof](https://github.com/eliottcassidy2000/math/blob/40abcc8286df275df0971cf16d422581507ea8e9/research/euclid-brier240-two-exceptional-covers-by-hand.md) shows the call count is an implementation statistic, not an arithmetic invariant.
* [March 14 tournament archive](https://github.com/eliottcassidy2000/math/blob/a247d733e2234239736417d98291c21e91e49b09/05-knowledge/results/level4_counting.out): a labelled five-vertex tournament has one arc per unordered pair, so there are exactly binom(10,4) = 210 possible four-arc subsets; 135 meet all five vertices. This use is only the subset count, not the exploratory variance formula in that session.

Numerical echo only. One count changes when the search is replaced by a hand proof, while the other is invariant under relabelling the tournament or reversing any arcs.
