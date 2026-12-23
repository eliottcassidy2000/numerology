# 728 — stationary mass versus elliptic torsion

- Current [S6004 affine twin reader](https://github.com/eliottcassidy2000/each-problem/commit/eeb9ac3acaf3313202ed4a2e75711cdfeb32df91): equal-letter mod7 stationary integer weights (29,55,301,110,56,58,119) sum to 728, giving a twin survivor fraction 145/182. The vector is verified by exact pushforward; this is fixed-length, not prime infinitude.
- Earlier [S25 elliptic curve audit](https://github.com/eliottcassidy2000/math/blob/432d099e1552c30a3e8dce49322af12d859e707b/04-computation/experiments/audit_S25_ec.py): point (56,728) on y²=x³+109x²+224x has order six. Direct doubling gives slope 16, 2T=(−28,−616) [check below]; the source exact group-law script computes 3T=(0,0). The denominator 728 of the stationary law and the y-coordinate are distinct roles, not a proved arithmetic relationship.

Correction of the intermediate arithmetic: the tangent slope is (3·56²+218·56+224)/(2·728)=15, so 2T=(4,52). The chord from T to 2T has slope 13, and 3T=(0,0). Both points satisfy the curve equation; 3T nonzero two-torsion and 2T nonzero imply order six.

Structural question: finite permutation versus noninvertible reset model. Elliptic translation by T is invertible of order six; the mod7 affine bank has a constant map and stationary nonuniformity. They have different mechanisms notwithstanding the shared numeral. 728=8·91=2³·7·13.