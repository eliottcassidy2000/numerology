# 307: a singular folded determinant and a prime controlling adjacency

In the [prime-field cyclic wrap](https://github.com/eliottcassidy2000/each-problem/commit/2f335782d0d150f3c8b687c898fc749890d92b88), 307 is one of the singular odd-sector primes. More precisely, the size-153 **fixed integral fold** has last Smith factor divisible by 307 only once. With D₀=D₁=1 and Dⱼ=j Dⱼ₋₁ + Dⱼ₋₂, the determinant of the stripped odd fold is D₁₅₃−D₁₅₂. The source's unit minor gives the Smith assertion, and the extra digit is computed here:

~~~python
p=307
a=b=1
for i in range(2,(p-1)//2+1):
    a,b=b,(i*b+a)%(p*p)
assert (a,b)==(64063,74194)
assert (b-a)%(p*p)==33*p
~~~

Thus the kernel on this fixed chart modulo 307² has size 307, not 307². This is not the larger space of all polynomial functions modulo a prime square.

An unrelated [Gilbreath cap-eleven adjacency construction](https://github.com/eliottcassidy2000/math/commit/92e80f76293467111a54004f7da8c596eda3b8fe) ends its guard list at the explicit pair (307,99). The progression ensures that a simultaneous hit of the marked prime positions would be consecutive. It neither guarantees a hit nor states that cap 307 is necessary.

Numerical echo only. One modulus is selected by a determinant zero, the other by an explicit choice of covering residues.
