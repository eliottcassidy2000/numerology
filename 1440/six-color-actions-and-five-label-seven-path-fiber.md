# 1440: six colors with reversal, or seven Hamilton paths on five labels

* The [wheel and frame audit, §16](https://github.com/eliottcassidy2000/each-problem/commit/6f9ed26645373851a5e2de48b95dcd66725c4970) uses all 6! × 2 = 1,440 actions. The [frame code](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-chromatic-number-of-the-Euclidean-plane-is-seven-December-9-2026/build/verification/parts.py#L4-L23) permutes labels and can reverse cyclic order, not just re-name an already projected count.
* A [prior digraph audit](https://github.com/eliottcassidy2000/math/blob/6cb892f2cb39cf37057a0d2aaa992a4e45574c3f/00-navigation/SESSION-LOG.md#L48721-L48728) finds 1,440 incomplete oriented graphs on five labeled vertices having exactly seven Hamilton paths. Here the count is a fiber of a statistic, not a group order. Tournaments in that audit never make seven paths.

This is a numerical echo. Acting freely by relabeling five vertices could produce orbits of size at most 120, so that relabeling alone cannot explain the second 1,440 as a single orbit like a freely marked six-color frame.
