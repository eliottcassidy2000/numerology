# 1440: a Farey determinant carried by Pythagorean legs

[Codex THM-1267](https://github.com/eliottcassidy2000/math/commit/71659e81b67490b7080999d2c7624c10153dc87f), section 4, compares the two weighted comb-envelope maxima 23/120 and 55/288. Their difference is exactly 1/1440.

There is more than a shared denominator:

    120=24*5, 288=24*12, 23*12-55*5=1.
    23/5 - 55/12=1/60.
    23/120 - 55/288=1/(24*60).
    gcd(120,288)=24, lcm(120,288)=1440.

So the two envelope values occupy adjacent positions of their common denominator lattice, with Farey-neighbor determinants before scaling. The two grid divisions 5 and 12 are the coprime legs of the primitive 5,12,13 right triangle. Its integer area is 30; the gap is 1/(48*30). The triangle's hypotenuse 13 is not a third grid denominator. For every positive primitive Pythagorean triple (a,b,c), Bezout gives integer r,s with rb-sa=1. Choosing a positive simultaneous translate gives a pair of fractions r/(24a),s/(24b) with distance 1/(24ab)=1/(48 triangle area). The 3,4,5 triple gives a parallel gap 1/288. This is a general exact rational construction, not a proof that those gaps occur as LRC maxima.

The nearest-residue phase census [transfer 493](https://github.com/eliottcassidy2000/each-problem/commit/05a554905160023ce11f28c3d9409daa7a57405d) uses another literal 23: detuned ratios tending to 2 have eligible density 23/315, since 563-270*2=23. That 23 also occurs in the same session's [mod-23 near-bijection](https://github.com/eliottcassidy2000/math/commit/a156e031c54700acf60464ee0546820219837956), but the mechanisms differ. The shared 24/1440 lattice echoes the prior rotary quantizer forest and the 144/1440 numerical theme; the equality is arithmetic, not an implication for model performance, Collatz or unrestricted Lonely Runner.
