# 2048: a memory lower bound and an adjoint horizon

* Actual prime-gap parity forces 2,048 distinct states at width eleven at full lookahead, by the cutoff 85 million. [Occurrence cograph certificate](https://github.com/eliottcassidy2000/math/blob/6cf93eace01414b4f9ea43ac857c5634c56d8cca/research/hardy-gilbreath-occurrence-cograph-prime-stencil-memory.md).
* The older [AMM exact golden-floor epoch R=2048](https://github.com/eliottcassidy2000/math/blob/663eb4b8a3546949272e0067e1dfaaf0aabce2ec/01-canon/theorems/THM-3601-amm-r2048-terminal-failure-adjoint-horizon.md) uses 2,048 as an epoch length, not a cardinality of residual states. The actual fixed rule fails at row 508 for offset 37, while its exact adjoint certificate forces a departure by row 195 for any surviving continuation.

The usable bridge is retrospective certification with a future witness: the AMM adjoint forces an earlier departure on a named path, while the prime occurrence graph forces two earlier machine states to have been distinct. They are not the same dynamics or the same notion of minimality.
