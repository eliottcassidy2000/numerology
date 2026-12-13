# 4096: seam row count and a block certificate scale

- **Graph seam.** [Fermat's exact seam replay](https://github.com/eliottcassidy2000/math/blob/27daec1316535c8882ed88331f9bede94e029e80/research/fermat_additive_seam_exact_4096_rectangle_cancellation_20261213.md) counts 1,046,528 failures in the best 4,096-row board; 4096 is the number of row labels, not failures.
- **Archimedean bound.** The [July 31 balanced-block computation](https://github.com/eliottcassidy2000/math/commit/4d9ef2d1d4a6ca8e2d559d239ab8d340fc487e39) runs the finite exact-integer archimedean bound through block parameter m = 4096 and obtains the certified lower bound rho(4096) > 6709/4201. This counts the scale of a binomial-inequality certificate, not the size of a seam graph.

Both appearances share an integer, not a known theorem relating the constructions.
