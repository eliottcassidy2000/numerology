# 3: a Rule 126 recurrence coefficient and a tournament register width

In the [public Rule 126 crossing-triple proof](https://github.com/eliottcassidy2000/abstract-structures/blob/a3514941ba2c74f32781e085cd3f3090224e46bc/abstract-concepts/rule126-cross-reset-triples-total-recurrence.md), the coefficient 3 occurs in `C_(k+2)=3 C_(k+1)+2 C_k`. The Gray-and-carry certificate verifies this recurrence for the single-cell orbit.

An unrelated [tournament digit architecture](https://github.com/eliottcassidy2000/math/blob/971e0f75fcbb9cb8d3d022956083dce9d2f18609/session203/twoport-digit-obstruction/PROOF.md) has peak active register width exactly three: retain two old ports, introduce one fresh vertex, then forget one of the three. Its obstruction concerns a fixed one-state operation on rooted tournaments.

This is a coincidence of integers. Neither recurrence nor obstruction is transferred by the match.
