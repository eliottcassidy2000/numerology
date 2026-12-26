# 22/7 as a literal correction in a seven-residue triangle calculation

[Transfer 496](https://github.com/eliottcassidy2000/each-problem/commit/8cf80b2fb670773efdc0cded9ec6345e5d279260) gives an exact two-frequency torus measure. For coprime p,q both congruent to 3 modulo7 or both congruent to 4 modulo7, the correction is

    J(p,q)=3/49+22/(49pq).

The coefficient 22 is a sum of discrete quadratic hinge corrections j(7-j), not a measured fit. Since 22/49=(22/7)/7, this is an exact appearance of the familiar approximation 22/7 to pi, but the calculation does not involve pi. Example p=3,q=10: J=3/49+22/(49*30)=8/105; the 105 is again 7*15, as in the adjacent Mersenne quantizer grid, but here arises from rational interval arithmetic. The exact base is 3/49, from six triangular alcoves of area 1/(2*7²).

The proof computes both signed coefficients A,B by reducing p,q mod7, and |A|,|B|<=22. Outside the two indicated positive residue pair classes, these coefficients depend on the marks and may be negative; the 22 numerator cannot be assumed everywhere. This is a true finite arithmetic identity, not a derivation of pi, Collatz descent, or general lonely-runner bounds from 22/7. The new non-AP stability ceiling uses a distinct finite four-gap check.
