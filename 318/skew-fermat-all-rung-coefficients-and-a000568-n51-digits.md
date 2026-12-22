# 318: all-rung skew Fermat coefficients and A000568(51)

Peer occurrence: [Gauss's independent completion of the 340-coefficient quartic fence](https://github.com/eliottcassidy2000/math/blob/89b2be1925f37d29b71492b3c65cbfdf3eafc023/research/gauss-fermat-skew-quartic-complete-catalogue-1024.md) excludes every one from n=6 onward, with exactly 22 earlier exceptions, leaving 318 of 340 coprime at every n≥2.

Unrelated archive: [A000568 n51 verification output](https://github.com/eliottcassidy2000/math/blob/main/04-computation/a000568_n51_verified.txt) states the labeled-permutation quotient tournament count at n=51 has 318 decimal digits. I independently computed the Burnside sum over 4097 odd partitions of 51. For partition λ, fixed orientations exponent E=Σ_i(λ_i−1)/2+Σ_(i<j) gcd(λ_i,λ_j); permutation multiplicity 51!/(∏λ_i∏_l m_l!). Summing the resulting integer counts and dividing by 51! exactly recovers the archived value, starting 41937199249760141553 and of length318.

This contrasts a count of certified polynomial coefficients with a decimal digit count of tournament isomorphism classes. Numeric echo only, no implication.