# CASE-001 — Variational Principles Across Mechanics, Statistics, and Statistical Physics

**Status:** Source-grounded conceptual case study; formal derivations included; empirical benchmark not yet run.  
**Date:** 2026-12-07  
**Research question:** Which relations among Hamilton's stationary-action principle, maximum-likelihood estimation, Bayesian variational inference, and thermodynamic free-energy minimization are exact mathematical relations, and which are structural analogies?

## Executive result

The four subjects share a broad optimization/variational architecture, but they do not form one undifferentiated mathematical theory.

1. **Bayesian variational inference and Gibbs equilibrium free energy:** exact identity after identifying the posterior with a Gibbs distribution and matching the energy, reference measure, and temperature scale. Their objectives differ by an additive constant equal to negative log evidence.
2. **Maximum likelihood and KL minimization:** exact at the population level when minimizing KL divergence from the data-generating distribution to a parametric model; empirical maximum likelihood minimizes empirical cross-entropy / KL up to a data-only constant. This is a statistical optimization relation.
3. **Hamilton's principle and the other three:** common variational form, but the optimization spaces and functionals differ. Hamilton's principle makes the action stationary over admissible paths with fixed endpoints; stationarity need not be a minimum. No direct theorem transfer follows from the shared word "variational".
4. **Potential bridge:** path-space probability measures and stochastic mechanics can connect action-like functionals with probability optimization, but this requires additional structures (path measure, noise model, temperature/noise scale, boundary conditions, and often Euclidean rather than oscillatory weights). It is a separate construction, not a consequence of notation alone.

## Theories compared

- Classical mechanics: stationary action over trajectories.
- Frequentist statistics: maximum likelihood over model parameters.
- Bayesian computation: variational approximation to a posterior.
- Equilibrium statistical mechanics: Gibbs variational principle for probability measures.

## Core result

The exact theorem and derivation are in `formal_derivations.md`. The mapping and mismatch ledger is in `mapping_matrix.md`. The source and verification log is in `validation_record.md`.

## Relation classification

| Pair | Classification | Status |
|---|---|---|
| Bayesian VI ↔ Gibbs equilibrium free energy | Exact formal identity under explicit identification | Proved in this case file |
| MLE ↔ population KL minimization | Exact optimization equivalence under model/data assumptions | Standard result; derivation recorded |
| MLE ↔ Bayesian VI | Related statistical objectives, distinct optimization variables and regularization/prior structure | Conditional relation, not identity in general |
| Hamilton action ↔ Gibbs free energy | Variational analogy; possible path-space bridge under added assumptions | No general equivalence asserted |
| Hamilton action ↔ MLE | Shared extremization architecture only | Analogy; no direct transfer established |

## What this case demonstrates about the method

A useful comparison must type the relation, name the spaces and functionals, state what is preserved, and expose what does not map. The most important output is not the observation that all four methods involve optimization; it is the precise separation of an exact KL/free-energy identity from weaker analogies.

## Remaining work

- Add a fully sourced mechanics reference and a textbook/primary-source citation for Hamilton's principle.
- Build a benchmark containing known-positive and hard-negative pairs.
- Test whether structured prompting improves relation typing and assumption detection over an unconstrained LLM baseline.
- Investigate one path-space bridge (e.g. Onsager-Machlup or Euclidean path integral) as a separate, technically specified extension.
