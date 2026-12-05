# Statement proposals for P27

Two statements, one Lean module each, over real numbers, finite sums and finite sets only, self-contained over
Mathlib. Keep every definition inside the statement's own namespace.

## P27.BitBudget

Reals eps E P tau with 0 < eps, 0 <= P, 0 <= tau; natural n.
Statement: (1) n * eps <= E -> n <= E / eps; (2) n * eps <= P * tau -> n <= P * tau / eps; (3) (2 * E) / eps = 2 * (E / eps).

Check before proposing: Divide by eps > 0.

Sanity check to include: eps = 2.9e-21 J (300 K), E = 1 J: at most 3.4e20 bit erasures; real chips use far more energy per bit.
Negative control to describe: With eps = 0 there is no bound; the floor must be positive.

The rationale must say what the model leaves out: the floor is an input to the model; P27 proves the arithmetic, not the physics or the Intelligence Bound.

## P27.NetRegenerative

Reals E c rho I with 0 <= E, 0 <= c, 0 < rho, 0 <= I. Definition: istar := c * E / rho.
Statement: (1) rho * I >= c * E iff I >= istar; (2) E <= E' -> istar E <= istar E'; (3) rho <= rho' -> istar rho' <= istar rho.

Check before proposing: Divide by rho > 0.

Sanity check to include: E = 1 GWh, c = 0.4 tCO2/MWh (400 t), rho = 0.02 t per dollar: I* = 20,000 dollars.
Negative control to describe: With rho = 0 (an investment that removes nothing) no amount offsets the compute.

The rationale must say what the model leaves out: removal rates are measured inputs with their own uncertainty (P16, P26 additionality).

## Next rung: P27.RegenerationPerBit (P27-T004, rung extension)

Combine P27.BitBudget and P27.NetRegenerative: at the energy floor, the regenerative investment needed per erased bit is at least c eps / rho, so any computing budget n has a provable minimum regenerative cost n c eps / rho, and real systems (energy per bit far above eps) owe proportionally more. Link P15 (energy flow) and P26 (additionality of the removals). Say plainly that this is accounting under a stated floor and does not prove the Intelligence Bound.
