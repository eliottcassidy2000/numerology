# 51: five-mask CRT decoding and an order in the tournament metagraph

- **Mask decoder.** The [five- and six-mask modulus audit](https://github.com/eliottcassidy2000/math/blob/480ed2d82f9bccdc66dc01cdc506def749c4eadc/research/hardy-gilbreath-five-six-mask-modulus-thresholds.md) finds 51 as the least modulus with a single injective row for five bits. The split (51=3\cdot17) is operational: modulo 3 detects whether the factor 12 was selected, and modulo 17, after removing that known contribution, the remaining four bits can be read.
- **Unrelated archival occurrence.** The order-51 [metagraph census receipt](https://github.com/eliottcassidy2000/math/blob/dc4512ecd201964a3026f90f9accb5bb74ecf06a/04-computation/a000568_n51_verified.txt#L1-L3) records the exact number (a(51)) of unlabeled tournaments on 51 vertices, an integer with 318 digits. Here 51 specifies the number of vertices before quotienting by vertex permutations; it is not a modulus.

The CRT split explains the decoder, not the tournament count. A shared index is not a transfer of either proof.
