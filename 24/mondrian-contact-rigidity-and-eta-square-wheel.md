# 24 is a size, not a symmetry: the Mondrian contact graph

Source: [Freeman Slaughter's exact coordinates](https://github.com/FreemanSlaughter/perfect-mondrian-rectangle/blob/main/construction/rectangular24_coordinates.csv) (Git blob e9386d851af74b5c11b45cdc098ccc87fd8a9491). I replayed positive sizes, placement within the canvas, all 276 pairwise interior and congruence checks, and equality of total area. The 24 rectangles have area 8,870,400 each and fill 16,128 by 13,200. This verifies the witness, not the [upstream computer-assisted minimality result](https://github.com/FreemanSlaughter/perfect-mondrian-rectangle/blob/main/minimality/README.md).

## Exact unlabeled test

Forget coordinates, tile dimensions, orientations and colors. Join two vertices only for positive-length common side contact (not a corner touch). There are 58 edges. Starting monochromatic, refine each color to (old color, sorted neighbor-color multiset). The successive numbers of classes are 1, 5, 20, 24. An automorphism preserves every refinement, so the full contact graph has trivial automorphism group.

The graph stays asymmetric after deleting any one contact. Among the 1,653 unordered pairs of contacts, exactly two deletions create symmetry:
- remove 1–23 and 16–19, revealing the transposition of 19 and 23;
- remove 16–21 and 22–24, revealing the transposition of 21 and 24.

These are deletion faults on the abstract graph, not geometric moves or new tilings. They are named seam tests of the same kind as the archived exact/noisy-read distinction: keeping the count of tiles is no substitute for keeping their adjacency; here the adjacency is rigid even with one absent entry. Duplicate shape tests and matching seam tests are separate properties.

## Mechanism map

| Where 24 occurs | Why it occurs |
| --- | --- |
| Cube rotations; S4 | Signed permutations of three coordinates with determinant +1 number 3!·2². The action on the four body diagonals is faithful, so the order-24 action is S4, not just a count. This is the group in the existing level-four modular-cover / K3 bridge in the [first-42 atlas](../first-42-structural-cross-index.md). |
| Hurwitz units; regular 24-cell | In quaternion coordinates the 24 unit vectors are the eight signed axes and the sixteen choices of (±1,±1,±1,±1)/2. They form the binary tetrahedral group 2T under quaternion multiplication. Conjugation on imaginary quaternions quotients ±1 and yields tetrahedral rotations A4. In particular this isn't S4: the quaternion group has central −1, and S4 has trivial center. |
| 24 as a modulus | All units in Z/24 have order dividing two: every odd square is 1 mod 8 and every unit square is 1 mod 3. Conversely, in any modulus with this property an odd prime divisor must be 3 (a field has at most two roots of x²−1), 9 cannot divide it (2²≠1 mod 9), and 16 cannot divide it (3²≠1 mod 16). Reduction of units to units modulo a divisor is surjective by CRT. Thus the allowable moduli are exactly the divisors of 24. In particular gcd of p²−1 over primes p≥5 is 24, already witnessed by p=5,7. |
| Dedekind eta; integral discriminant | Euler's pentagonal exponents satisfy 24·k(3k−1)/2+1=(6k−1)². Multiplying q^(1/24) into the pentagonal series therefore gives the eta exponents as unit squares divided by 24. Translation τ→τ+1 acts by a primitive 24th root, so 24 is exactly the first power mixing down to integer q exponents and trivial translation phase. The full modular statement is η^24=q∏(1−q^n)^24, the normalized weight-12 discriminant. [DLMF, eta series](https://dlmf.nist.gov/23.17.E6) and [discriminant](https://dlmf.nist.gov/27.14). |
| Golay, Leech and sphere packing | Here 24 is a coordinate length: the extended binary Golay code enters the Leech lattice construction, and that lattice gives the optimal packing in R^24. That is an actual code-to-lattice bridge; it isn't a consequence of the Mondrian count or S4. [Sloane's construction](https://citeseerx.ist.psu.edu/document?doi=787f565d2c6868a24205e2b8494532f4e599c5d2&repid=rep1&type=pdf), [packing proof](https://arxiv.org/abs/1603.06518). |
| Mondrian | The combinatorial count is 24; its naked contact graph has no group of order 24, and not even any nonidentity symmetry. |

The arithmetic link to the old odd-table thread is precise but limited. The unit multiplication table mod 24 is the XOR table of three binary coordinates, by CRT and the elementary abelian unit groups modulo 8 and 3. For consecutive primes p,p+2d both at least 5, subtraction of their square congruences gives d(p+d)=0 mod 6. Mod 3 this restricts the starting residue for any specified nonzero gap residue, but does not bound prime gaps or say that absolute differences evolve linearly mod 3. Mod 2 the relation is automatic. This is consistent with the atlas's distinction between a Boolean stencil and an integer carry.

## Exact replay from the CSV

Python 3, standard library. Pass the linked CSV as the only argument.

```python
import csv, itertools, sys
rows = [list(map(int, row.values())) for row in csv.DictReader(open(sys.argv[1]))]
assert len(rows) == 24
area = 0
E = []
for i, x, y, w, h in rows:
    assert 0 <= x < x+w <= 16128 and 0 <= y < y+h <= 13200
    assert w*h == 8870400 and w != h
    area += w*h
assert area == 16128*13200
for (i,x,y,w,h),(j,u,v,s,t) in itertools.combinations(rows,2):
    dx = min(x+w,u+s)-max(x,u)
    dy = min(y+h,v+t)-max(y,v)
    assert not (dx > 0 and dy > 0)
    assert sorted((w,h)) != sorted((s,t))
    if (dx == 0 and dy > 0) or (dy == 0 and dx > 0):
        E.append((i,j))
assert len(E) == 58
V = list(range(1,25))

def autos(deleted):
    nbr = {i:set() for i in V}
    for i,j in set(E)-set(deleted):
        nbr[i].add(j)
        nbr[j].add(i)
    C = {i:0 for i in V}
    counts = [1]
    while True:
        keys = {i:(C[i],tuple(sorted(C[j] for j in nbr[i]))) for i in V}
        lab = {v:k for k,v in enumerate(sorted(set(keys.values())))}
        C = {i:lab[keys[i]] for i in V}
        if len(lab)==counts[-1]: break
        counts.append(len(lab))
    def search(p, remaining):
        if not remaining:
            yield tuple((i,p[i]) for i in V if p[i]!=i)
            return
        candidates = {i:[j for j in remaining if C[i]==C[j] and
            all((k in nbr[i]) == (z in nbr[j]) for k,z in p.items())]
            for i in V if i not in p}
        i = min(candidates,key=lambda k:len(candidates[k]))
        for j in candidates[i]:
            yield from search({**p, i:j},remaining-{j})
    return counts, sorted(set(search({},set(V))))

assert autos([]) == ([1,5,20,24],[()])
assert all(autos([e])[1] == [()] for e in E)
bad = {D:P for D in itertools.combinations(E,2) if len(P:=autos(D)[1]) != 1}
assert bad == {((1,23),(16,19)):[(),((19,23),(23,19))],
               ((16,21),(22,24)):[(),((21,24),(24,21))]}
```
