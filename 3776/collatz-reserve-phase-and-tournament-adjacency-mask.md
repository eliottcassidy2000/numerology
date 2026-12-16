# 3776: an original Collatz reserve phase and a tournament mask

[Euler's original reserve comparison](https://github.com/eliottcassidy2000/math/blob/2922b9329cbea286bdeed58af6d5a3aa1f23ba52/research/collatz-physical-reserve-triangle-eighteen-tables.md), [shared in the table discussion](https://app.slack.com/archives/C0CR5PHT4LR/p1797404864408319), uses 3776 as one of three product phases on the twenty named modular tables. That triangle closes on eighteen tables; later work replaced this phase for the all-table triangle.

The [archived tournament-majority search](https://github.com/eliottcassidy2000/math/blob/fc3a0761e9961752d53927c5a33ceb7a9168bb90/05-knowledge/results/tournament_majority_search_20261014.out) displays a 12-vertex tournament whose zero-based row 4 is encoded by 3776. Direct bit decoding gives outneighbors {6,7,9,10,11}; (2^6+2^7+2^9+2^{10}+2^{11}=3776). Checking the entire displayed matrix verifies exactly one arrow per pair and ten directed three-cycles.

The tournament integer encodes labeled adjacency; the Collatz integer sets a product scale. No correspondence follows.
