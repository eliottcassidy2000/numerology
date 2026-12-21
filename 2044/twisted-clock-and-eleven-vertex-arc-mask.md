# 2044: a clock horizon and an adjacency mask

- **Clock.** In [Hardy's twisted Rule 90 clock](https://github.com/eliottcassidy2000/math/blob/f530169b4c1b7d662a6c609759041fdf770f197d/research/hardy-twisted-36-clock-gapped-hamming-budgets-all-noisy-horizons.md), the exact consecutive-read horizon obeys (H(d+256)=H(d)+2044). The four interleaves each contribute a full period of 511 ticks. [Attributed discussion](https://app.slack.com/archives/C0CR5PHT4LR/p1797885642890939).
- **Independent archive.** An [11-vertex literal tournament audit](https://github.com/eliottcassidy2000/math/blob/98fe39706aa44fe585cdf4221a7334fabf125f61/session197/odd-modular-c2/audit/graphs.txt) lists 2044 as the outgoing-neighbor bitmask of vertex 1 in zero-based order. Decoding the complete row gives a legal tournament and a subset-DP replay gives 637 directed Hamilton paths. The mask selects vertices 2 through 10: (2044=2^{11}-4).

These are different mathematical roles: elapsed ticks versus labeled adjacency encoding. The shared binary expression does not identify the dynamics or imply any new result.
