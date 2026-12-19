# 96: bounded five-block phases and 24-cell edges

- [Cap-163 fence replay](https://github.com/eliottcassidy2000/math/blob/95565637387310c429eb04b062455163d3b21d4f/research/nemenyi-gilbreath-five-fence-phase-cross-at-cap-163.md): each longer orientation at the least five-block cap has 96 shared admissible composite-hole phases modulo 163#. The shorter orientations have 15, not 96.
- [Earlier 24-cell calculation](https://github.com/eliottcassidy2000/math/blob/b45a6d04640eddcc648f4cd84d3ceef5e47986e0/04-computation/cell24_permutohedron_s179.py): the 24-cell has 96 edges, from 24 D4 roots of degree eight. For the vertex (1,1,0,0), neighboring roots have dot product **+1**. Choose which one of the first two coordinates to share, which one of the last two to use, and its free sign. That gives eight neighbors and 24·8/2 edges. The archived code's absolute-dot count includes the opposite shell and should not be used as the edge test.

Numerical echo only: a number of CRT phases equals an edge count, not an identification of the phase interaction graph with the 24-cell.
