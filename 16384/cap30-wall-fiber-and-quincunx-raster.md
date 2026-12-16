# 16,384: a cap-30 wall fiber and a quincunx raster

- The [cap-30 adjacent swap classification](https://github.com/eliottcassidy2000/math/blob/72961010d0055cf52469acb25fa738f4bbec7f66/research/littlewood-gilbreath-wheel128-exact-wall-alias-and-third-moment.md) gives 2^14 = 16,384 marked wheel tapes with exactly the unedited wall and seam: one independent bit for each parity-neutral legal swap. This is not a count of prime sequences.
- The unrelated [March quincunx codec audit](https://github.com/eliottcassidy2000/math/blob/3370ddb75f7edc0fddf0ad69e33d9b3f3a63f07a/05-knowledge/results/quincunx.out#L6-L11) records raw size 16,384 for its 128-by-128 checkerboard raster, the number of one-byte sample positions. The quincunx encoding occupies 317 bytes in that benchmark, not 16,384.

A cardinality of swap choices and a raster size are independent occurrences.
