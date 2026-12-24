# 20160: squarefree identity replay and a phase denominator

[Transfer S27](https://github.com/eliottcassidy2000/each-problem/commit/bc3d3b1ed8963f8dbe3761881ac195ac8026d4a8) compares two formal identities independently for 20 samples at each n=3..8 on every subset. The total check count is 40(8+16+32+64+128+256)=20160. The identity itself is exact at all orders.

The [THM-4233 common-grid tail](https://github.com/eliottcassidy2000/math/blob/06b7dbf1f1b54dc81692b59f843e31d52da62bb8/05-knowledge/results/lrc14_resonance_zero_exact_tail_thm4233.out) records grid 20160 at k=6, outsider pair (5k+2,7k+3)=(32,45): common denominator 14·32·45=20160. The [source theorem](https://github.com/eliottcassidy2000/math/blob/06b7dbf1f1b54dc81692b59f843e31d52da62bb8/01-canon/theorems/THM-4233-pair-specific-primitive-observable-oscillation-haar-charts.md) is a restricted pair-specific primitive oscillation result, not an unrestricted Lonely Runner proof.

A chosen finite verification budget echoes an intrinsic common denominator on another carrier. The former grows by doubling vertex subset counts, the latter by multiplying the coprime phase denominators. This is a numerical echo, not an equivalence.
