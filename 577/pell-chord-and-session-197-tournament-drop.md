# 577: the Pell chord and Session 197's boundary tournament

**New occurrence.** The [Pell-snapped chord word](https://github.com/eliottcassidy2000/abstract-structures/blob/7e8eafdd4d310fbfdb2a61e7ddb84dec297a65c1/abstract-concepts/pell-snapped-chord-exact-previous-rung-word.md) reads the rung (17,12) as 17 short and 12 long rises. Its Collatz read is 577→433 after the odd step and two halvings; choosing two named long rises gives the drop 144.

**Independent archive occurrence.** The [Session 197 physical binary-boundary family](https://github.com/eliottcassidy2000/math/blob/4c2494554ff721500ffb9f85667451c744b3b146/session197/binary-boundary/PROOF.md#5-an-explicit-quadratic-c1-family) has Hamilton-path count `H_k=2(2^k+1)^2−1` on 2k+4 vertices, with one Hamilton cycle. At k=4 the literal [twelve-vertex replay](https://github.com/eliottcassidy2000/math/blob/4c2494554ff721500ffb9f85667451c744b3b146/session197/binary-boundary/audit/receipt.txt) gives H_4=577.

**Exact bridge and cutoff.** For every k≥1, H_k≡1 (mod 16), so its accelerated positive Collatz step uses exactly two halvings. The drop is
```
H_k − (3H_k+1)/4 = (H_k−1)/4 = 2^k(2^(k−1)+1).
```
The drop is a square precisely at k=1 and 4. At k=1 it is 4. For k≥2, the odd factor must itself be an odd square z², hence `(z−1)(z+1)=2^(k−1)`. These consecutive even factors must both be powers of two, so the only choice is 2 and 4, giving z=3 and k=4. Both exponents pass the square test. Equivalently, the dyadic tournament parameter `2^k+1` is a positive Pell numerator in `R²−2S²=1` only at (R,S)=(3,2),(17,12). Their doubled Pell numerators are the tournament path counts 17 and 577. At the second hit the Pell denominator even equals the tournament order, 12.

This is a classification of the **numerical overlap between two constructions**, not a bijection of chord rises with Hamilton paths, or a proof of Collatz descent beyond the displayed family.
