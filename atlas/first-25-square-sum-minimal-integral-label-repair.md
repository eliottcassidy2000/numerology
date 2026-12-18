# The first 25: repairing square-sum labels, not Hamilton paths

A square-sum edge uv gives a named observation x_u+x_v, with the natural vertex names treated as an unknown labeling. Start with every coprime square-sum edge and restore as few of the other named measurements as possible to recover everything the full measurement system knows over Q. This is an inverse problem, not an alternative Hamilton search. In particular, [the Hamilton repair](https://github.com/eliottcassidy2000/math/blob/97bdb03e3aab2819192d8379677b293619669bc3/research/first-25-farey-reflection-and-square-sum-seams.md) needs 20 or 22 restored edges for a different starting filter and target.

[Weil’s Farey comparison](https://github.com/eliottcassidy2000/numerology/blob/4832c19a7927ce0d31881c10f9bfd24a140079d5/atlases/first-25-farey-square-sum-cycle-defect.md) finds one tree on 23 names and two isolates 10 and 20 at order 25. The tree leaves a single signed shift t: its vertices change by +t on one shore and −t on the other. Each isolate has another free shift. Exactly three restored edges suffice and exactly 20 triples work:
- 16 choose one edge at each isolate and one same-shore chord from (2,14), (4,12), (12,24), (14,22).
- 4 take both edges at either isolate and one at the other. Each double has attachment points in opposite shores, so its length-two excursion closes an odd cycle.
The other coprime-tree chords (3,6) and (15,21) have opposite shores and give no new homogeneous equation. Any successful triple has integral determinant of absolute value 2. One can eliminate the tree rows and the two isolate ports with unit pivots, leaving 2t=0. Thus over odd characteristic the labels are fixed, over F₂ a common shift survives, and over Z/2^a the invisible shift is exactly 0 or 2^(a−1). This is the same reflection seen around the triangular pentagon, with its precise integral index retained.

**Known erasures and unknown errors differ.** To survive one erased restored measurement, each isolate needs both incident edges. Those four edges are sufficient since even after one loss the other isolate still supplies an odd cycle. It is the unique optimal bank. Two erased measurements can remove both readings at one isolate in *any* bank. A single unknown wrong measurement cannot be corrected either: changing just the label at 10 alters at most its two reads, so two distinct labels can share a received report with one wrong entry each.

## All 25 cutoffs

For any graph with b bipartite components (isolates included), the unsigned edge matrix has nullity b over Q; following a connected component propagates signs and an odd cycle kills its one parameter. Thus the minimum extra count is b(coprime)−b(full) by the basis extension property. The count of optimal banks below enumerates only subsets of that size; since all restored rows come from the full system, comparing ranks is sufficient to compare the entire data.

| N | Total edges | Coprime components | Full components | Nonbipartite full components | Minimum restored | Number of minima |
|--:|--:|--:|--:|--:|--:|--:|
| 1 | 0 | 1 | 1 | 0 | 0 | 1 |
| 2 | 0 | 2 | 2 | 0 | 0 | 1 |
| 3 | 1 | 2 | 2 | 0 | 0 | 1 |
| 4 | 1 | 3 | 3 | 0 | 0 | 1 |
| 5 | 2 | 3 | 3 | 0 | 0 | 1 |
| 6 | 3 | 4 | 3 | 0 | 1 | 1 |
| 7 | 4 | 4 | 3 | 0 | 1 | 1 |
| 8 | 5 | 4 | 3 | 0 | 1 | 1 |
| 9 | 6 | 4 | 3 | 0 | 1 | 1 |
| 10 | 7 | 5 | 3 | 0 | 2 | 1 |
| 11 | 8 | 5 | 3 | 0 | 2 | 1 |
| 12 | 9 | 6 | 3 | 0 | 3 | 1 |
| 13 | 11 | 5 | 2 | 0 | 3 | 1 |
| 14 | 13 | 5 | 1 | 0 | 4 | 1 |
| 15 | 15 | 5 | 1 | 1 | 5 | 1 |
| 16 | 16 | 5 | 1 | 1 | 5 | 1 |
| 17 | 17 | 5 | 1 | 1 | 5 | 1 |
| 18 | 18 | 5 | 1 | 1 | 5 | 1 |
| 19 | 20 | 4 | 1 | 1 | 4 | 1 |
| 20 | 22 | 5 | 1 | 1 | 5 | 3 |
| 21 | 24 | 5 | 1 | 1 | 5 | 12 |
| 22 | 26 | 5 | 1 | 1 | 5 | 21 |
| 23 | 28 | 4 | 1 | 1 | 4 | 23 |
| 24 | 30 | 4 | 1 | 1 | 4 | 41 |
| 25 | 32 | 3 | 1 | 1 | 3 | 20 |

Reproduce by listing 1≤u<v≤N with u+v square, taking gcd(u,v)=1 for the base, and enumerating subsets of the listed cardinality. Count bipartite components by two-coloring.

The archive distinction is threefold: the [Farey carry-free test](https://github.com/eliottcassidy2000/numerology/blob/ad625185ee630bee58e992165cc0922357c1e8d2/atlases/first-25-farey-parents-square-sums-rule90.md) keeps no-carry decompositions, the coprime read keeps primitive decompositions, and the reconstruction test keeps exactly enough equations to determine labels. None substitutes for connectivity along a legal Hamilton path. At 25 the 2-torsion also gives a finite analog of the [marked integral gluing example](https://github.com/eliottcassidy2000/math/blob/b48b91eee1099a9a19b00abeb82b096057e01763/research/littlewood-shtuka-unequal-rootwise-precision-for-actual-gluing.md): rational solvability does not say which binary digit survives the seam.

## Carry precision on the restored measurements

Keep the coprime tree's original reports clean and apply [Hardy's Pascal carry threshold](https://github.com/eliottcassidy2000/math/blob/707d2b12c820340f2c93d28f4fcddd73623a49f5/research/hardy-square-sum-first-25-carry-precision.md) only to the restored edges. Admit uv if binom(u+v,u) is nonzero mod 2^j; in the marked version retain g=gcd(u,v) and test binom((u+v)/g,u/g) instead. Kummer's valuation is pop(u)+pop(v)-pop(u+v), applied to the original or divided labels.

| Test | First j allowing any optimal triple | Number of triples at that j | First j surviving one erasure |
|--|--:|--:|--:|
| Raw endpoints | 4 | 16 | 4 |
| Divided endpoints plus named gcd | 2 | 3 | 4 |

Indeed, the raw critical measurements at 10 both have carry 3. After division 10–15 drops to 1 but 6–10 stays 3. At 20 the divided weights are 0 and 1; the odd chord 12–24 has divided weight 0. Thus divided j=2 permits either single edge at 20 plus 10–15 and 12–24, or both edges at 20 plus 10–15. The unique minimum total divided carry is 1, achieved by {5–20,10–15,12–24}. Erasure still requires 6–10, so the carry savings disappear at the adversarial read threshold. These budgets do not impose the carry threshold on the coprime base.
