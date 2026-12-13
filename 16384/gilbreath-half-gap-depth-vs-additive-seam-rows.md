# 16,384: half-gap tape versus additive-seam row count

- [Gilbreath discussion](https://app.slack.com/archives/C0CR5PHT4LR/p1797187633996929): the first paired-corner pass covered the left edge of a tape of 16,384 actual prime half-gaps. This was a finite test, later extended in the [integer corner proof and replay](https://github.com/eliottcassidy2000/math/commit/f14f91d90c14cfc273e3974506f3c2e2c336458c).
- [Independent additive-seam calculation](https://github.com/eliottcassidy2000/math/blob/2a3ae9ffcc1e3ccd9d471424d6c5e65006a75834/research/shannon_additive_seam_16384_coupled_signed_cap_20261213.md): 16,384 is the row count of the board; the signed caps and rectangle inequalities constrain the possible high-direction subspaces.

The shared number is the dyadic rung 2^14. In the first problem it is a replay horizon, in the second a design size. None of the numerical bounds transfers on this basis.
