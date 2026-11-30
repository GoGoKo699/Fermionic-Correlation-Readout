# Reproduce the finite checks

Use Python 3.10 or later. The checks have no external dependencies.

```bash
python3 verification/run_all.py
```

Expected output

```text
Path products and terminal commutation verified for 0–32 links.
Interval coloring, gate budgets and inclusion probabilities verified.
```

The first check multiplies ordered Majorana monomials with exact phase arithmetic. It verifies the signed path identity, including a zero-link on-site measurement, and the pairwise commutation of all measured local parities.

The second check verifies that each color is a disjoint interval family, path colors obey the link-layer budget, and each target meets the finite inclusion guarantee. It compares the closed-form inclusion probability with complete enumeration on small inputs and on a congested matching.

[Reference scheduling code](schedule.py) uses zero-based Majorana indices and exposes the draw, retained targets and exact inclusion probability. Use the [protocol](../science/protocol.md) to convert each retained target into local parity measurements and signed postprocessing. The [converse](../science/converse.md) proves the copy lower bound separately.
