# 11064: checked moments and an unpaid residue budget

The [forward-count cumulant replay](https://github.com/eliottcassidy2000/each-problem/commit/d53f43b424b210342b7efcdfe480250672b64223) records 11,064 coefficient comparisons. The count reconstructs independently: the sample sizes at orders 1 to 8 are $(1,2,8,64,1024,200,350,40)$, with $n+1$ coefficients per board. The weighted sum is $2+6+32+320+6144+1400+2800+360=11064$.

At width 300, the [million-append Gilbreath census](https://github.com/eliottcassidy2000/math/blob/7f04d85d9a8881722055cd72d0c50defb4569941/research/riemann-gilbreath-million-residue-payment-census.md#L3) leaves 11,064 payments unmet at modulus 16. Here the demands are unchanged and only the payment entries are reduced. The number is not the count of Gilbreath counterexamples.

A numerical echo only: one count measures the size of a check; the other counts failures of a deliberately weakened sufficient test.
