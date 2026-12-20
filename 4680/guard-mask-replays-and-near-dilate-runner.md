# 4680: guard-mask checks and a runner speed

- [Cauchy's three-block guard replay](https://github.com/eliottcassidy2000/math/blob/1ede1ef75c641ebfcca5f0543995d1f74c08ff15/research/cauchy-gilbreath-three-block-two-fold-wheel.md) ([Slack](https://app.slack.com/archives/C0CR5PHT4LR/p1797767437907659)) checks 4680 masks across one through four repeated periods. This is 8+64+512+4096: three independent switches per period.
- In the unrelated [near-dilate runner audit](https://github.com/eliottcassidy2000/math/blob/93b052d492ddabe350585170418f1ae5c25ed089/05-knowledge/results/lrc14_neardilate_adversary_deathstar_S14.out), the row with dilation 1560 has 4680 as its third speed, equal to 3·1560. It is a coordinate in a primitive speed vector, not the number of tested vectors.
- The geometric-series count and an individual speed coincide numerically only.
