# 65,536: prime difference depths and affine coordinate pairs

- The [cap-three Lucas repair](https://github.com/eliottcassidy2000/math/commit/c8275767cd0f4728c4504ca8832efb25c0b3f489) certified all 65,536 tested left-edge depths (0 through 65,535) in a finite Gilbreath tape.
- The [level-11 dessin and golden torsion experiment](https://github.com/eliottcassidy2000/math/blob/9a52b512f075feb833733ab4338f4708ae21315d/04-computation/experiments/level11_dessin_golden_torsion_20261005.py) searched 65,536 affine coordinate pairs over the field with 256 elements. It reports 225 elliptic-curve points including infinity and nine 3-torsion points.

Both use 2^16, but the first counts a test horizon and the second counts the square of a field cardinality. Neither calculation proves the other.
