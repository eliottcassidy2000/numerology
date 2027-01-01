# 1526: a primitive-base count versus a failed graph census

- [Five-family speed audit](https://github.com/eliottcassidy2000/each-problem/commit/c3dbc945c17e53e504ca6ebd7ef6d68061e199af): of 1578 generated rows there are 1536 distinct bases, of which 1526 are primitive. Here deduplication alone would overcount by ten.
- [Historical G₈ run](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/05-knowledge/results/gn_edges_n8_full_s213.out): an output reports 1526 edges, but explicitly obtains only 506 classes rather than the expected 6880. Even its displayed degree sum 3240 differs from the printed twice-edge comparator 3052. The number is a record of a failed control, **not a verified edge count**.

Numerical echo only. The useful common check is to audit the underlying equivalence classes before using any total.
