# Fermionic Correlation Readout

How many copies of an unknown fermionic state does a local Gaussian circuit need to estimate a requested set of two-point correlations?

On a line, the answer depends on how many requested correlations touch one Majorana and how many cross one link. Neighboring vacuum modes can supply Bell pairs that let a terminal occupation measurement read a distant correlation. A cut bound limits how many such correlations the same copy can reveal.

## [Saving modes or measuring across a cut](science/crossing-visibility.md)

With g early crossing gates and q modes retained per lab, the best uniform visibility for a later crossing question has order min{1, (√g + q)/n}. The [joint analysis](science/crossing-visibility.md) connects this model with [Majorana-Readout-Compression](https://github.com/GoGoKo699/Majorana-Readout-Compression).

## Many correlations with noisy reports

The [weighted copy bounds](science/extension.md) cover any requested set with independent occupation-report errors at a fixed known rate p below one half. For each pair at distance R, charge (1−2p)^(−2k) at its two Majoranas and every link it crosses, with k = max{1, ⌈R/(2D)⌉}. Replacing the ideal loads by these weighted sums gives the optimal copy count up to logarithmic factors. A schedule of staggered transfers achieves it with at most one extra noisy report per pair.

[Worked exercise](learning/MILESTONES.md) · [Finite check](verification/check_extension.py)

## Copy bounds with ideal readout

Let $`\Delta`$ be the largest number of requested pairs incident on a single Majorana and $`F`$ the largest number whose paths cross any link. Allow up to $`w`$ Gaussian gates across a link per layer and $`D`$ layers of link gates. For additive error $`\varepsilon`$, the one-copy-at-a-time resource law, up to logarithmic factors, is

```math
T = \widetilde{\Theta}\!\left(
\frac{\max\{\Delta,F/(wD)\}}{\varepsilon^2}
\right).
```

| Requested correlations | Copies up to logarithmic factors |
| --- | --- |
| All pairs within distance $`R`$ | $`\Theta(R^2/[\min(R,wD)\,\varepsilon^2])`$ |
| A single distant pair with one link gate per layer | $`\Theta(1/\varepsilon^2)`$ |
| $`m`$ disjoint pairs crossing the same link | $`\Theta(\max\{1,m/(wD)\}/\varepsilon^2)`$ |

The [converse](science/converse.md) allows arbitrary pure vacuum workspace, adaptive choices between independent copies, and classical processing of the entire terminal occupation record. The upper bound uses parity-preserving Gaussian gates with pairing, terminal occupations and local vacuum modes.

## One correlation with noisy readout

For one pair of Majoranas at distance $`R`$, suppose each occupation report flips independently with known probability $`p<1/2`$. With $`D\ge1`$ link layers, the [optimal noisy readout](science/noisy-readout.md) has contrast

```math
(1-2p)^{\max\{1,\lceil R/(2D)\rceil\}}.
```

A circuit transports Bell half-modes so it needs only one report per measurement station. Their signed product estimates the target from all shots. Even adaptive circuits that use the full record and arbitrary local vacuum cannot improve the resulting single-target copy law. At fixed nonzero report noise, keeping the copy cost constant requires depth proportional to distance.

## Fidelity to a signed Majorana matching

To estimate the overlap with a known signed matching of Majorana dimers, sample one product of its generators and pair its support in physical order. Every link then carries at most one Bell pair, even for target matchings with many crossings. The [fidelity protocol](science/dimer-fidelity.md) uses one Gaussian link layer and terminal occupation readout, with a copy count independent of system size at fixed accuracy and confidence under ideal readout.

[Quantum-Magic-Batch-Fidelity](https://github.com/GoGoKo699/Quantum-Magic-Batch-Fidelity) uses ordered pairing for products of magic axes. The two projects exchange that sampling idea and the Bell-path construction for line hardware.

## Run the readout

1. **Schedule the requested pairs.** Color their intervals along the line so that paths of the same color use disjoint sites. Sample color classes, then drop any pairs that share a data Majorana. The [sampling rule](science/protocol.md) bounds each pair’s probability of surviving.
2. **Prepare and measure.** For each selected link, prepare an even two-mode Bell pair from vacuum. At each site, a Gaussian rotation maps the requested commuting local Majorana parities onto occupations. Measure occupations once at the end.
3. **Estimate the correlations.** Multiply the signed local readouts along each retained path. Average the resulting scores with inverse inclusion weights to estimate each requested correlation.

The circuit uses $`O(s)`$ local vacuum modes per site and $`O(ns)`$ two-mode gates per copy when it selects $`s`$ color classes on an $`n`$-site line. The link-pair preparation takes $`O(\lceil s/w\rceil)`$ layers, followed by a constant number of on-site layers. Each run consumes one prepared input copy. The method accepts any physical fermionic input state, including states outside the Gaussian family.

## Read the science

| Question | Source |
| --- | --- |
| What do the circuit and copy bounds assume? | [Model](science/model.md) |
| Why does multiplying local outcomes measure one distant observable? | [Construction](science/protocol.md) |
| How do covariance and a hardware cut constrain every allowed readout? | [Converse](science/converse.md) |
| How can a congested dimer target have a shallow fidelity measurement? | [Signed matching fidelity](science/dimer-fidelity.md) |
| What is the optimal single-pair readout under independent report flips? | [Noisy readout](science/noisy-readout.md) |
| What do existing fermionic shadows and Gaussian swapping supply? | [Related work](references/RELATED_WORK.md) |

With no auxiliary modes, a depth-$`D`$ Gaussian readout is blind to an isolated bilinear beyond distance $`2D`$, even if the reader keeps every occupation. The ancillary construction avoids that restriction in the ideal model. The [visibility account](science/robustness.md) explains the limit without auxiliary modes and the contrast of the original one-layer Bell path.

## Learn and reproduce

Start with the [learning route](learning/README.md) and its [30 milestones](learning/MILESTONES.md). The [reader guide](llms.txt) locates exact arguments and checks.

Run the finite checks with Python 3:

```bash
python3 verification/run_all.py
```

The [verification guide](verification/README.md) explains the checked examples and their scope.

## Local pairing as a phase receiver

Two separated Gaussian receivers with a common pairing phase recover a positive fraction of the logarithmic phase information. Each uses only local gates and a terminal occupation measurement.

[Derivation](science/local-pairing.md) · [Fermi-Sea-Phase-Readout](https://github.com/GoGoKo699/Fermi-Sea-Phase-Readout)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
