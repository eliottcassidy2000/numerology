# 4: a rejected Ferrers coefficient versus four cuboid square tests

- Ferrers: in the linear mod-five read of the five carry words 000,001,010,100,101, normalize the first nonzero coefficient to 1. Trying c=4 makes the values at 101 and 000 coincide, because 1+4=0 modulo 5. That repetition rules out one candidate coefficient.
- Unrelated archive occurrence: the [perfect-cuboid modular sieve](https://github.com/eliottcassidy2000/math/blob/af411b33133d4a9bb4ecb2ae3a02250c6b0a78c6/04-computation/cuboid_euler_s90cu.py#L12-L27) checks four square conditions on the triple of edge lengths: three face diagonals and the space diagonal. Here four counts constraints rather than labeling a candidate residue. The code is a finite local test, not a perfect-cuboid proof.

Coincidence only.
