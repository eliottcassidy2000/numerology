# 8064 as a marked-bank size and a free-orbit count

The [S19b transfer replay](https://github.com/eliottcassidy2000/each-problem/commit/6aa38461b0457f76147d40d447302dd565c43ca0) uses 64 sampled boards per order 3 through 8 and all subsets of the remaining n−2 vertices. The check total is 64(2+4+8+16+32+64)=8064.

The [archived quarter-tiling bank](https://github.com/eliottcassidy2000/math/blob/06baf344cbc2de14e9af24fc895bc69c86621211/05-knowledge/results/quarter_tiling_model_kps.out) has 2^15 marked tilings at order seven and 256 size-two blue orbits. The displayed 8064 black size-four orbits follow from (32768−512)/4=8064=128·63. Thus the same power-of-two times Mersenne count is reached by a geometric sum of sampled subset banks versus an orbit quotient after subtracting a fixed-type stratum. The sample size is chosen, not intrinsic; equality is a numerical echo rather than an equivalence or additional proof of the archived group action.

Different from the existing 8064 Collatz phase and anti-witness mass entry.
