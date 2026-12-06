# 4. Preliminary Originality and Prior-Art Report

**Review date:** 2026-12-06  
**Status:** Preliminary scoping review; not a completed systematic review or novelty certification.

## Executive assessment

The broad proposition that AI can support cross-domain discovery is already established in adjacent work. A defensible contribution must be narrower than "use AI to compare papers" or "use LLMs to find analogies".

The proposed project focuses on the transition from candidate cross-domain correspondence to typed formal relations, explicit transfer conditions, and independently validated mathematical or scientific propositions. The central unit of analysis is a **validated transfer claim**, not a similarity score or retrieved paper pair.

## Relevant prior-art strands

| Strand | Representative source | Existing contribution | Implication |
|---|---|---|---|
| Structure-mapping / analogy | Gentner (1983) | Relational rather than surface-feature mapping; systematicity in analogy. | Build on structural comparison; do not claim to invent relational analogy. |
| Scientific AI agents | Gottweis et al., Co-Scientist (2026) | Multi-agent generation, critique, refinement, and evaluation of scientific hypotheses. | Hypothesis generation and agent debate are not sufficient novelty claims. |
| Cross-domain mechanistic retrieval | Zhou & Jia, MCDF (2026) | Domain agents, mechanism schema, topic/mechanism evaluators, and ranking of structural-isomorphism candidates. | Automated cross-domain mechanism retrieval is a close competitor. |
| Literature-based discovery | Swanson and subsequent LBD work | Discovery of implicit links across disconnected literatures. | Literature linkage and open discovery are established foundations. |
| Formal methods / theorem proving | Proof assistants and formal verification literature | Machine-checkable validation of formal claims. | Formal tools provide validation; generation is not proof. |

## Initial novelty boundary

Potential contributions, subject to further review and experiments:

1. A typed ontology distinguishing analogy, homomorphism, embedding, isomorphism, interpretation, reduction, complementarity, and competition.
2. A protocol that extracts theories independently, maps structures, and records mismatches and assumptions before proposing transfer.
3. A validation-centered output format in which every candidate discovery includes a precise mapping, transfer conditions, and an independent proof/computation/empirical test.
4. An evaluation benchmark scoring not only retrieval or analogy quality, but also transfer validity and reproducibility of verification.

These are research hypotheses about the project's possible contribution, not established priority claims.

## Claims not to make

- AI-assisted cross-disciplinary discovery itself is new.
- This project is the first to identify structural isomorphisms across disciplines.
- An LLM's proposed mapping is a mathematical proof.
- Formal isomorphism automatically establishes empirical or explanatory equivalence.
- Novelty has been established by a limited keyword search.

## Next prior-art review

Search and code separately: analogical reasoning and structure mapping; computational analogy and structure-mapping engines; literature-based discovery; cross-domain mechanism retrieval and scientific knowledge graphs; AI scientific hypothesis generation; formal interpretation and theorem transport; proof assistants; and scientific-discovery benchmarks.

For each source record bibliographic metadata, exact contribution, task, representation, evaluation target, relevant limitations, and overlap with this method.

## Initial source records

1. Gentner, D. (1983). "Structure-mapping: A theoretical framework for analogy." *Cognitive Science*, 7(2), 155–170. DOI: 10.1016/S0364-0213(83)80009-3.
2. Gottweis, J. et al. (2026). "Accelerating scientific discovery with Co-Scientist." *Nature*. DOI: 10.1038/s41586-026-10644-y. Verify publication metadata and version against publisher record.
3. Zhou, H. & Jia, G. (2026). "Mechanism-centric cross-domain retrieval for scientific discovery: LLM agents for structural isomorphism beyond semantic similarity." *Knowledge-Based Systems*, 351, 116667. DOI: 10.1016/j.knosys.2026.116667. Verify full text and bibliographic details before relying on specific method claims.
4. Swanson, D. R. (1986). "Undiscovered public knowledge." *The Library Quarterly*, 56(2), 103–118. DOI: 10.1086/601720.

## Preliminary conclusion

The project has a plausible methods contribution if formal relation typing, transfer conditions, and independent validation are central. Originality depends on a benchmark and case studies demonstrating an advantage over existing retrieval, analogy, and agentic discovery systems.

## CASE-001-specific prior art

The first calibration case adds a more precise prior-art boundary:

| Existing work | Established result | Consequence for this project |
|---|---|---|
| Blei, Kucukelbir & McAuliffe (2017), variational inference review | KL/ELBO objective identity for Bayesian posterior approximation. | Do not claim the VI/free-energy identity as new. |
| Bröcker (2018), stochastic variational data assimilation | The continuous-time SDE MAP path uses the Onsager–Machlup functional; a residual-square energy functional is not generally sufficient. | Use the OM correction as a hard-negative benchmark for superficially similar cost functionals. |
| Radomski & Dołęga (2024), FEP versus Hamilton's principle | Directly distinguishes logical equivalence from formal analogy and argues for the weaker analogy reading. | The FEP–Hamilton comparison is an existing debate, not a new discovery of this project. |
| Vargas et al. (ICLR 2024), controlled Monte Carlo diffusions | Connects variational inference and optimal transport through divergences on path space. | Path-space VI and diffusion connections are established prior art. |
| Huang, Zhou & Duan (2025), jump-diffusion OM functional | Derives OM functionals for jump-diffusion processes. | OM path-action theory already extends beyond Gaussian diffusion settings. |

The case's methodological refinement is to require the variational object, objective type, admissible domain, and reference measure in every comparison record. This is a proposed evaluation criterion for the method, not a priority claim about the underlying mathematics.

