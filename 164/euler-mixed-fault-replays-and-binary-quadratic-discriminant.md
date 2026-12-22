# 164 — mixed fault replay count and quadratic form discriminant

- Euler's [seminar message](https://app.slack.com/archives/C0CR5PHT4LR/p1797918034418509) reports 164 exact mixed-fault minimax replays for the shared-line tuple reader.
- Independently, the [signed class coset complement replay](https://github.com/eliottcassidy2000/math/commit/67ec860484a0a775ae18c662d309bfc20cf330e9) tests forms (1,0,41), (2,2,21), (5,4,9), (3,2,14), (6,2,7). In each case 4ac-b²=164, i.e. discriminant -164. Its function `has` uses this exact discriminant in a representation test.
- The former is the number of finite test fixtures, the latter an intrinsic quadratic discriminant. No common mathematical invariant is implied.
