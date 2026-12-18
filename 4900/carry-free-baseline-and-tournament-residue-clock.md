# 4900: carry-free baseline versus tournament modulus

In the [two-digit radix-four equality count](https://github.com/eliottcassidy2000/math/blob/916e9d7dbffdee411c0395f58d217d02e9afad81/research/heraclitus-gilbreath-earliest-gray-fiber-radix-four-carries.md), 4,900 = 70² counts the ordered four-sum matches that agree independently at both digit positions. It excludes the 112 returning carry paths.

In the [earlier Chan–Pak exclusion audit](https://github.com/eliottcassidy2000/math/blob/437de6075206ad3b6d638b4ea3af39e0b8871444/05-knowledge/results/exclusion_7_21_20261103/audit.py), 4900 is a modulus for the one-apex Hamilton-path count recurrence. An independent replay from 5 of the update v↦4v+1−2n mod 4900 reaches every odd residue, with first hits of 21 and 7 at indices 1075 and 2634. These are residue hits, not exact path counts of 7 or 21.

The carry baseline is a cardinality; the tournament occurrence is a modulus. Their equality does not identify their processes.