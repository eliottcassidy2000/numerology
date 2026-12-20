# 2775: erasure pairs and Berggren tariff hits

- [Independent 5×6 mixed-bank replay](https://github.com/eliottcassidy2000/math/blob/d233e33351004d7d41b65602b8c523fdd0f29a4f/research/hardy-mixed-triangle-sharp-shore-extension.md): a distance-three bank has 75 reads, and all binomial(75,2)=2775 erasure pairs leave full rank.
- [Berggren horn audit log](https://github.com/eliottcassidy2000/math/blob/b770a7219a3eb749e12faa80d8653c9bdd640a8f/05-knowledge/results/lrc14_berggren_horn_defect_tariff_thm3368.out) reports 2775 tariff hits in 5175 score checks. The [script](https://github.com/eliottcassidy2000/math/blob/b770a7219a3eb749e12faa80d8653c9bdd640a8f/04-computation/lrc14_berggren_horn_defect_tariff_thm3368.py) counts a hit when the weighted outer deficit is at most the correction K and then verifies the middle score is nonnegative.

**Numerical echo.** In the first instance 2775 is the size of the entire two-erasure test set. In the second it is the number of cases meeting a criterion within a larger test set; it is not a binomial universe of erasures.
