# 385: exact test count versus sample frequency

The [single-double shifted runner calculation](https://github.com/eliottcassidy2000/each-problem/commit/4c07c3cd57d8478dd21609a4408722e59676ef9b) checks the family with speeds L+1 through L+r and 2L+r+1. It takes each r from 2 through 12 and each L from r−1 through 40. This really is 40+39+…+30 = 385 parameter pairs. The all-length formula uses the common midpoint, not extrapolation from the finite check.

In an [earlier nine-vertex tournament sample](https://github.com/eliottcassidy2000/math/blob/e435c667521ccae7af64f76446dfaacc0303d281/05-knowledge/results/h_spectrum_n9.out#L1-L24), 385 out of 5,000,000 trials have Hamilton path count 31. The displayed frequency 0.000077 is a sample statistic, not a census of isomorphism types.

Numerical echo only. One count follows from the bounds of a loop; the other depends on the sampled boards.
