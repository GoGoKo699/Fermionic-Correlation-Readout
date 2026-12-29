# Reproduce the finite checks

Use Python 3.10 or later. The checks have no external dependencies.

```bash
python3 verification/run_all.py
```

Expected output

```text
Path products and terminal commutation verified for 0–32 links.
Interval coloring, gate budgets and inclusion probabilities verified.
PASS: 139,434 signed Jordan–Wigner basis identities
PASS: 1,814 rematched schedules with maximum link load one
PASS: 396 shared-site cases with distinct Majorana endpoints
PASS: 810 schedules with original link congestion above one
PASS: 27 exact independent-report parity contrast checks
PASS: 904 routed terminal schedules with correct Majorana signs
PASS: 40 exact vacuum-conditioning contrasts and 160 garbled Bernoulli laws
```

The first check multiplies ordered Majorana monomials with exact phase arithmetic. It verifies the signed path identity, including a zero-link on-site measurement, and the pairwise commutation of all measured local parities.

The second check verifies that each color is a disjoint interval family, path colors obey the link-layer budget, and each target meets the finite inclusion guarantee. It compares the closed-form inclusion probability with complete enumeration on small inputs and on a congested matching.

The [fidelity checker](check_dimer_fidelity.py) enumerates all perfect matchings through four data modes, all generator subsets and sign choices, and computes both operator actions on each Fock basis vector. It also checks link loads, endpoint sharing, report counts and the attenuation identity for independent report flips. The exact [fidelity proof](../science/dimer-fidelity.md) covers the general line.

[The noisy-readout check](check_noisy_readout.py) tracks mode transport and local occupation signs for both endpoint Majoranas. It checks simultaneous port use, link budgets and the exact product identity. Small rational covariance chains check the vacuum conditioning contrast, and explicit stochastic kernels verify the binary simulation. The [proof](../science/noisy-readout.md) establishes the upper and lower bounds for the full model.

[Reference scheduling code](schedule.py) uses zero-based Majorana indices and exposes the draw, retained targets and exact inclusion probability. Use the [protocol](../science/protocol.md) to convert each retained target into local parity measurements and signed postprocessing. The [converse](../science/converse.md) proves the copy lower bound separately.

## Many correlations with noisy reports

From the repository root run `python3 verification/check_extension.py`. The [script](check_extension.py) checks finite instances of the [argument](../science/extension.md). Its assertions do not certify the general theorem.
