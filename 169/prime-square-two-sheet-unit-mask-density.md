# 169 = 13²: a two-sheet mask on every nonzero residue

[Prime-power mixed-beat classification](https://github.com/eliottcassidy2000/each-problem/commit/6684cb26db77ca1bcd3b8059fe0407bb988172b1) proves the sharp unit-layer fraction 2/13, uniquely attained at period 169 among odd prime powers for strict radius 1/14. Its 24 dangerous unit residues are ±1,...,±12, out of phi(169)=156=12*13. This is not just the fraction: modulo 13 each nonzero residue occurs exactly twice, so there are two hits in every 13-sheet fiber. Multiplying by any unit preserves the two-hit property.

This generalizes. For odd prime p, take the strict radius 1/(p+1) and period p^e. Let m_e=floor((p^e-1)/(p+1)); using p=-1 mod(p+1),

    m_e=(p^e-1)/(p+1) for e even,
    m_e=(p^e-p)/(p+1) for e odd.

For e>=2, floor(m_e/p)=m_(e-1). Hence the unit fraction is exactly

    F_e = 2(m_e-m_(e-1))/(p^(e-1)(p-1))
        = 2/(p+1)*(1+(-1)^e/p^(e-1)).

At e=1 no unit is dangerous and the same expression is zero. Thus the prime itself, prime square and prime cube have exact fractions 0, 2/p, 2(p-1)/p²; later even and odd powers alternate around 2/(p+1) with geometric error. At p=13 this is 0,2/13,24/169, then converges to 1/7. The initial excess is 2/13−1/7=1/91=1/(7*13). This is a legitimate signed modular multiplication construction relating the p,p²,p³ and odd/even themes.

The 24 and 156 are unit fiber sizes here, not group automorphism or attention quantizer claims; 169 versus 163 is merely a numerical neighbor without an established transfer. The 13 in the 5–12–13 Pythagorean triple is another exact arithmetic setting, not a proof of a connection to its triangle. No Fermat-prime, Collatz, Pollock or general LRC implication.
