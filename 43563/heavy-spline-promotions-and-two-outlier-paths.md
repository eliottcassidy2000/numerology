# 43563: eligible first speeds versus a Hamilton path count

* In the [six-swap spline pass](https://github.com/eliottcassidy2000/each-problem/commit/ae1a86e78819f2add3840988d22584b6a7d560c6), the initial 130,657 candidate pairs (seven-speed core, new speed) reduce to **43,563** by the actual fourth-difference test. This counts eligible promotions, not complete covering sets or distinct speeds.
* The [two-outlier witness file](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/harmonic_chan_pak_two_outlier_witnesses_32769_65535_20261210.tsv#L5399) assigns the word `00021020122` to $H=43563$. Replaying the [tournament encoding](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/harmonic_chan_pak_two_outlier_spectrum_through_131071_20261210.md) by subset and final vertex gives the counts
  `253, 265, 246, 356, 508, 716, 1033, 1745, 2657, 4215, 1351, 13080, 17138`.

Numerical echo only. Selecting a different weight can change the first count without changing the second.
