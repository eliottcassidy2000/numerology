# 16384: a seam board and a quincunx input size

- The [additive-seam proof](https://github.com/eliottcassidy2000/math/blob/9bdfc664490fdf581300e173afcb516736c407fb/research/heraclitus_additive_seam_exact_16384_signed_rectangle_feedback_20261213.md) uses 16384 rows, with unrestricted optimum 16,769,024.
- The [older quincunx codec benchmark](https://github.com/eliottcassidy2000/math/blob/c07ef0ffb127f73c3689d700820d21c2af9c2295/05-knowledge/results/quincunx.out#L6-L12) lists 16384 raw bytes for its 128×128 checker image, with a successful roundtrip. Those bytes represent a square image lattice, not a binary address space or a count of pairs.

Numerical echo only. The power 2¹⁴ comes from fourteen binary address coordinates in the seam and from two seven-bit pixel coordinates in the image.