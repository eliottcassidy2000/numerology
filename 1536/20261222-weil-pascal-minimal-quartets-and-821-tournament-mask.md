# 1,536: Pascal cocircuit count and the ninth marked row of an 821-path tournament

- [Lagrange's Pascal-trie circuit and cocircuit classification](https://github.com/eliottcassidy2000/math/blob/e69bb00caef62c79fe3fa71e6396120a2f8c5d4b/research/lagrange-pascal-trie-all-circuits-and-cocircuits.md) gives 1,536 minimal harmful four-erasure supports at depth 27 on 32 addresses (in addition to 48 harmful pairs). [Slack report](https://app.slack.com/archives/C0CR5PHT4LR/p1797907917594159).
- [Earlier S197 feedback-two 821 exact audit](https://github.com/eliottcassidy2000/math/blob/db92472a377e305de026032969cf6e3ffcf4fccb/session197/fixed-two-821/audit/check.py) explicitly checks the physical 11-vertex row list [974,2028,2040,2032,2019,1985,1920,1792,1536,1024,1]. The ninth row is 1536=2^9+2^10, so it points to the two later zero-indexed vertices 9,10. That graph has 821 directed Hamilton paths and minimum feedback vertex deletion size two, verified by the audit.

One occurrence is a cardinality, the other a labeled bit mask. Numerical echo only.
