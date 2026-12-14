# 12: coupled wheel radius and a two-endpoint bitmask

- **Crossing wheel chart.** The public [overlapping-spans calculation](https://github.com/eliottcassidy2000/math/blob/b11dcc4fd75cdeb19afdb33848961752f63fab3c/research/gilbreath_overlapping_wheel_spans_cycle_inverse_20261214.md) imposes δ₁+δ₂≥12 and δ₂+δ₃≤−12 in the fixed zero-step residue chart mod 3. Each condition separately requires radius 6. Together δ₁−δ₃≥24 forces radius 12, attained by (12,0,−12).
- **Unrelated tournament occurrence.** The earlier [independent Chan–Pak star replay](https://github.com/eliottcassidy2000/math/blob/f58d5764cb4560559b10b84f7aadee796d3b736f/05-knowledge/results/chanpak_moonshine_prime_blocks_20261118/star_4096_replay.py) uses the endpoint tag bitmask 12 (binary 01100) on its labeled five-vertex board. It reports the corresponding exact profile tuple (11,37,5) and checks the tagged path subtraction identity for that mask; 12 is the endpoint mask, not a path count.

Shared integer only: neither inequality nor tournament replay implies the other.
