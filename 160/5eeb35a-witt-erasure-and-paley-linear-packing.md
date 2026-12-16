# 160: Witt cutoff and a weighted Paley packing contribution

- [Witt rail erasure, exact public example](https://github.com/eliottcassidy2000/math/blob/5eeb35a426468f6117aa5212c44f8c32128b3389/research/rh-witt-rail-erasure-resilience-and-one-rail-matching.md), by the author of that public artifact: at (p=2,k=4,D=160), the conflict graph has chromatic number 11 and needs 19 tap deletions to admit one rail. Here 160 is the degree cutoff.
- [Independent Paley packing computation](https://github.com/eliottcassidy2000/math/blob/cbb51e9e815d6635bcf4713171753caaec0b5353/04-computation/pi_ip_v3_89c.py): the order-seven Paley tournament has 80 single directed odd cycles and seven disjoint pairs. Evaluating the resulting packing polynomial at two gives (1+160+28=189). Here 160 is the weighted contribution of singleton packings in that one tournament, not the order-five automorphism census or the top-degree all-zero staircase contribution.

Numerical coincidence only; neither identity implies the other.
