# 4275: a test count and a variance numerator

The [Farey denominator replay](https://github.com/eliottcassidy2000/each-problem/commit/2ce28cfded716a52275bb9a0830d9db438182456) checks 3 ≤ n ≤ 20, n+2 ≤ q ≤ 250. This is exactly Σ(249−n) = 4275 pairs, not the number of surviving numerators.

In the [March five-tournament calculation](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/ocr_hidden_geometry.out#L98-L103), 4275/32 is instead a product of variances. A direct replay over the 1024 labeled orientations gives Var(Σ outdeg²)=15/2 and Var(H)=285/16 for H the Hamilton path count, so the product is correct. A caution about the next line: the actual covariance is −45/4. Its square is 2025/16, **not** 225. Dividing that correct square by 4275/32 does give 18/19.

The matching integer is incidental. The comparison also illustrates why checking a final ratio does not certify the inputs.
