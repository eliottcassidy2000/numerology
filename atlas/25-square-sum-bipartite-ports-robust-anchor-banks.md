# Bipartite port switches change the robust label anchors at 25

Combine [the first-25 label model](https://github.com/eliottcassidy2000/numerology/blob/b80f43c4bf4fc67af9d5a3df42b22c7b0df7a7bf/atlas/first-25-square-sum-minimal-integral-label-repair.md) with [Hardy's two port cuts](https://github.com/eliottcassidy2000/math/blob/98a504d3ac452ddcf76cfd6caf8805b2bdef4f5d/research/hardy-square-sum-25-bipartite-carry-pareto.md). Keep the square-sum measurements on the selected connected bipartite graph. A direct anchor reads one named vertex label. Without any erasure, exactly one anchor anywhere removes the signed shift. For one disclosed erasure of either an edge measurement or an anchor, both sides of every bridge must receive an anchor, and there must be at least two anchors so an anchor erasure is also covered. Equivalently contract the bridges' complement into blocks and put anchors in every leaf block of the resulting tree (two anywhere if it is a single block). Necessity follows by erasing the pendant bridge; sufficiency follows because both components of every cut edge of the tree contain a leaf.

| Retained bipartite board | Bridges | Minimum anchors | Choices of minimum bank |
|---|---:|---:|---:|
| Port 12, deleting 1–15 and 1–24 | 1 | 2 | 24 |
| Port 1, deleting 1–15, 2–7, 4–5, 11–14, 12–24 | 9 | 2 | 16 |
| Port 1 plus the normalized mod-32 cut 13–23 | 13 | 2 | 1 |

In the first row the bridge is 7–18: read 18 and any other label. In the second row one leaf block is {18}, and the other is {1,2,3,4,6,8,10,12,13,14,15,17,19,21,22,23}. In the third row the only pair is **{18,23}**. Deleting 13–23 is not part of the five-edge switch cut, but sends the observer's flexible 16-site endpoint into a compulsory singleton. Each board has the permanent leaf 18, so even if every vertex has one direct anchor, two erasures or one wrong answer cannot be tolerated: changing x_18 affects at most the anchor at 18 and the 7–18 measurement.

Replay: list uv with 1≤u<v≤25 and u+v a square, remove the named edges, delete each remaining edge in turn to find the bridges, and take the components after deleting all bridges. The counts are products of the sizes of the two pendant blocks. This is a reconstruction theorem for arbitrary rational (or integer) labels; it does not select a hidden Hamilton path or add a new spanning path.
