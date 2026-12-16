# Beal’s order-three paper: equation audit and an elliptic factorization of the 12-cover

Source: the attached 45-page December 14 preprint, [public copy](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf). Section numbers below are those of the paper. This is a structural and numerical audit, not a verification of the imported spectral-height inequality. [Sutherland’s verification report](https://math.mit.edu/~drew/beal/) concerns the separate formal Beal and Fermat arguments, not a line-by-line certification of this manuscript. The [parallel equation ledger](https://github.com/eliottcassidy2000/numerology/blob/3d729c851eef90768d35ff934fcae338e1c0e354/papers/beal-order-three-equation-ledger.md) records the longer list of subsidiary constants. The additions here are an elliptic decomposition, exact cross-checks, and a tighter reconstruction of one chosen cutoff.

## Read the number in the equation, not in isolation

| Location | Numbers | What fixes them |
|---|---|---|
| §§1–2 | 3, 4 | Three is the first permitted power exponent and the first failure layer of the height margin. Four is the next fullness threshold, not the number of factors of a cubic. A cube may be 4-full, for instance a twelfth power. “Order three” in the prime product means v_p(T)=3, **not** multiplicative order of a unit mod p. Both notions occur, in different steps. |
| §§1.2, 7.4 | 2,3,7 and 41/42; 42 bits | The maximal hyperbolic reciprocal sum is 41/42, so the gap is 1/42. The separate 42 in 2^42 is an additive height budget, chosen by comparisons and not supplied by triangle geometry. The optional abc calculation's 1763/1764 is (43×41)/42²; the main proof does not invoke that calculation. |
| §2.1 | 2^57, 2^19, 23,299, 546,773, 271,433,350, 167, 258 | The height estimate sets the finite search limit; its cube-root boundary is 2^19. The first two non-power-of-two counts are set sizes; 271,433,350=23,299×23,300/2 counts unordered pairs including equality. 167 and 258 are sum and difference hits before coprimality, not numbers of primitive solutions. |
| §§2.2–2.4 | 3, 6, 7, 9, 13, 38, 804 | ρ²=−3 gives the one ramified prime and the norm form. There are six Eisenstein units, so odd primes ≥7 permit unit absorption. A primitive cube-root-of-unity prime has ℓ≡1 mod 3, hence ℓ≥7; this turns Q/3^j<exp(75.08) into k≤38. The 9 in three-cube descent comes from 3 in the cubic coefficient times the ramified factor 3. In the p=7 trace proof, 804 is the uniform magnitude bound while 7, 8, 9, 13 are successive residue filters. The surviving trace magnitudes 1, 128=2^7, 729=3^6 are forced by the power/divisibility test *below that bound*, not new universal constants. |
| §§3–4 | 6, 12, 1/6, 1/12, 1/4, 2,3,5 | The cube map followed by the square/fourth-power maps gives degrees 6 and 12. The reciprocal degree coefficients are distinct from the 1/4 log 3 norm term. Only primes 2 and 3 need exceptional treatment in the marked geometry. Under the chosen frequency windows, p≥5 has no simultaneous nonempty slots. |
| §§4.1–4.2 | [1,2), [2,5), [1,4), 13/10, 3/2, 13/20, 4/15, 1/3 | The intervals and layer numbers are design choices. Integrating with dz/z² forces 13/10 and 3/2 for those choices. The contact coefficients are then exact overlap integrals (for example the first cover at 2 gives 1/2+3/20). They do not count flags. The 156 and 18 clearing factors, and the coefficients of log 2, 3, 5, 7 and Γ in §4.2, price that fixed profile. The 12 log-series terms, gamma evaluation at 10 and Machin inputs 5 and 239 are verification choices, not geometry. |
| §§5–6 | .09989, .04202, .10009; .12199, .05112, .10729; 1/8, 7/78, 5/36, 7/18 | The decimals are conservative rates certified by the weight and log choices in (5.4). The first two rates on D sum to .14191 below 1/6 at order 3, but .17311 above it at order 4. On X either measured rate exceeds 1/12. The unmeasured order-three loss 1/8 becomes 1/24 per unit of σ since σ=3 log P. At 2 the sign pair coalesces and at 3 the three roots coalesce; the remaining fractions bound the resulting local corrections in the prescribed profiles. At 3 the 3/2 threshold in Lemma 6.3 is forced by scaling a cubic by a uniformizer of valuation 1/2. |
| §7 | 37.54, 55, 57, 65, 42; 5027, 4362877 | The finite-place losses plus archimedean remainders are divided by a positive gain margin. 37.54 is a natural-log estimate and is rounded to 55 bits. For the pair bound β=24(.10009−1/12)=5027/12500, hence 3/β=37500/5027. Summing and switching covers gives γ=4362877/5850000 and 3/γ=17550000/4362877. All bit budgets are sufficient cutoffs. The search counts in Corollary 7.3 count generated sets and matches, not primitive solutions. The base index set r,…,2r−1 for full-number enumeration is a complete interval of residue classes mod r, which is why it suffices. |
| §7.6 | 9, 432, 108, 324, 34,992, 73, 595, 919, 271, 438 | The general map from x³−y³=m uses X=12m/(x−y), Y=36m(x+y)/(x−y) and curve Y²=X³−432m². At m=9 this fixes 108, 324, 34,992. The point (73,595) gives denominator 6×73=438 and numerators 595±324=919,271. Exact check: 919²+919·271+271²=3·73³, and 919/271≡64≡8² mod 73, with 8=2³ and 73=Φ₃(8). This **is** an order-three mechanism. The other factor 919−271=648 matches the number in the project’s finite Erdős #600 search, but no common mechanism follows from that equality. |
| §8 | 12,13,14,15,16,29; 53, 81,243,729,57; 121,400,343 | These lengths correspond to successive changes of argument, not geometric dimensions. 53 is the first prime congruent to 1 mod 26, once 13 itself is excluded by low valuation. The 81,243,729 arise in the cubic-root approximation, and 57 mod 81 is its smallest rounding gap, not the 57-bit budget. The least-prime-factor cutoff 29 for an unknown perfect-power repunit is imported. The actual values are 11², 20², 7³, with independent prime-order mechanisms. |
| §9 | 2,3,4,6, 9−8, 5/4, 3/4 | The square-square exception is the rational unit hyperbola. Signed higher powers reduce via primitive denominator clearing and the fourth-power descents; the last exponent possibilities 3 and 6 both give cubes, and the surviving nonzero point yields 3²−2³=1. The exact 2-adic valuation of 8 is three, excluding exponent six. |

For the repunits, the general elementary split behind the examples is this. For odd p∤x with d=ord_p(x)>1 dividing n, the valuation of the repunit is v_p(x^d−1)+v_p(n/d). If d=1 it is v_p(n). Thus Zsigmondy can supply the order but not the needed valuation 1 or 2. In the three examples, 11 has order 5 at base 3 and occurs squared, 5 has order 4 at base 7 and occurs squared, and 7 has order 3 at base 18 and occurs cubed. The remaining 2⁴ in the second example comes from (7+1)(7²+1)=8·50. Also the last length-12 test is **mod 19²**, not mod 192: N₁₂(18)≡114 mod 361.

## New geometric link: the 12-cover’s genus-four closure splits elliptically

Work first over C. For the base value t⁴, adjoining t and then
```
u³=(1+t)/(1−t),   v³=(1+it)/(1−it)
```
gives the geometric Galois closure. The two functions have disjoint zero and pole supports at ±1 and ±i, so are independent modulo cubes. The rotations t↦it, u↦v, v↦1/u give the cyclic order-four action on the nine Kummer choices. The order is 36, with branch inertia 4,4,3 over 0,∞,1; hence Riemann–Hurwitz gives genus 4. This agrees with the [team’s geometric group calculation](https://github.com/eliottcassidy2000/math/blob/a6f779cceab7d07b4d1b2d8d0f5135b11efb3465/research/beal-six-flag-integral-symmetry-and-twelve-cover-monodromy.md).

The four order-three quotient directions in the Kummer deck group split **two plus two**. The two single-root quotients have genus zero. The diagonal quotients, generated by uv and u/v, are isomorphic under quarter-rotation and have genus two. For z=uv, eliminating t gives
```
(z³−1)(1+it²)=(z³+1)(1+i)t.
```
Its discriminant is −2i(z⁶−6z³+1), giving the genus-two model C: y²=z⁶−6z³+1 over C. Pull back holomorphic forms from the two diagonal quotients to the genus-four curve. Their two-dimensional spaces intersect trivially because the two order-three subgroups generate the full Kummer group, with rational quotient. Thus its Jacobian is geometrically isogenous to J(C)².

Now set q=z+1/z and v±=y(z±1)/z². The two reciprocal involutions give elliptic quotients
```
v±²=(q±2)(q³−3q−6).
```
Putting q=∓2+1/X and converting each cubic to short form gives
```
E+ : Y²=X³+21X−26,       j+=9261/8=21³/8,
E− : Y²=X³−51X+142,      j−=−132651/2=−51³/2.
```
Their displayed discriminants are −2¹⁵·3³ and −2¹³·3³, recovering precisely the primes singled out by flag reduction. These elliptic curves are not unrelated: (3,8) is a 3-torsion point on E+, and the degree-three map with
```
f(X)=X+96/(X−3)+256/(X−3)²,
(X,Y) ↦ (f(X),Y f'(X))
```
lands on Y²=X³−459X−3834, the −3 twist of E−. The identity follows by direct rational substitution. Hence over C the genus-four Jacobian is isogenous to **four copies of one elliptic isogeny class**. This is a genuinely different elliptic connection from the Legendre j-map on the original genus-zero cover. It identifies what is hidden by just counting the 12 sheets and six flags; it is not an additional input to the height inequality.

## One budget check: 65 is sufficient but not intrinsic

Using exactly the paper’s local coefficients, change the switch in §7.3 from a=.455 to a=.457. At this value the positive root defining R_D has upper bound 1.855544, certified using .5933045 as an upper bound on a^(2/3). Hence R_D<.30909. Monotonicity gives the same bound on the entire D side. With the manuscript's C_D<−.072 and V=.6757, the additive bits charged by D and X now bound respectively by 64.920037 and 64.923659. The largest-term case of X is below 58.416666. Thus the same argument gives 2^64.924 instead of 2^65 in the pair bound, without changing 37500/5027. This is a small *conditional numerical sharpening of that paper's derivation*, not an independent Beal proof. It does not change the chosen integer bit budget.

### Rational replay of the budget and examples

```python
from fractions import Fraction as Q
def core(x):
 y=(x-1)/(x+1)
 z=2*sum(y**(2*j+1)/(2*j+1) for j in range(12))
 return z,z+2*y**25/(25*(1-y*y))
def log(x):
 k=0
 while x<1: x*=2;k-=1
 while x>2: x/=2;k+=1
 l,u=core(x);a,b=core(Q(2))
 return (l+k*a,u+k*b) if k>=0 else (l+k*b,u+k*a)
a=Q('.457'); w=Q('.5933045'); z=Q('1.855544')
assert w**3>a*a and z**3>3*w*z+4-2*a
assert log(z)[1]/2<Q('.30909')
F=Q('.17311');G=Q('.10009');K=G-Q(1,12);beta=24*K
assert beta==Q(5027,12500)
D=(2*(Q('.30909')-Q('.072'))-F*log(1-a)[0])/(2*F-Q(1,3))/log(Q(2))[0]
X=(Q('.6757')-G*log(a)[0])/K/log(Q(2))[0]
C=Q('.6785')/K/log(Q(2))[0]
assert max(D,X,C)<Q('64.924')
def inv_mod(a,p):return pow(a,-1,p)
for p,e in [(73,3),(2,3),(3,5)]:
 z=919**3-271**3;k=0
 while z%p==0:z//=p;k+=1
 assert k==e
assert 919**2+919*271+271**2==3*73**3
assert 919*pow(271,-1,73)%73==64 and 64*64%73==8
assert [sum(x**j for j in range(n)) for x,n in [(3,5),(7,4),(18,3)]]==[121,400,343]
assert sum(pow(18,j,19**2) for j in range(12))%19**2==114
for A,B,J in [(21,-26,Q(9261,8)),(-51,142,-Q(132651,2))]:
 assert Q(1728*4*A**3,4*A**3+27*B**2)==J
print([float(x) for x in (D,X,C)])
```
