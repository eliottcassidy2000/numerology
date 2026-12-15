# 256: anchored rank width and Kodak center-crop side

- **Euler, Gilbreath:** at width 256, three anchored views (left, right, and XOR) certify common-kernel exclusion for a sufficiently late hypothetical first failure. [Slack source](https://app.slack.com/archives/C0CR5PHT4LR/p1797370524668489), [rank replay](https://github.com/eliottcassidy2000/math/blob/3649167a5808803a39d7bdef0c399379861f0b3a/research/gilbreath-three-views-exact-shared-rank-defect.md).
- **Independent archive occurrence:** the TIC codec comparison uses center crops 256 pixels on each side; the displayed read is a reversible color-difference transform applied before predictor/compression. [Pinned codec benchmark](https://github.com/eliottcassidy2000/math/blob/2ff2e0c78e91a06309b7de5be811e97ea46714db/04-computation/tic/README.md#results-on-kodak-benchmark).

The two sizes count unrelated things: columns in a binary linear rank certificate versus spatial crop length. Neither computation verifies the other.
