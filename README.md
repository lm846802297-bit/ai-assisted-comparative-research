# AI-Assisted Comparative Research

**Working title:** AI-Assisted Comparative Research as a Method of Scientific Discovery  
**中文题目：** 作为科学发现方法的 AI 辅助比较研究  
**Status:** Research framework v0.1 — foundational specification; empirical validation pending  
**Project repository:** https://github.com/lm846802297-bit/ai-assisted-comparative-research  
**Initial framework drafted:** 2026-12-06  
**Repository initialized:** 2026-12-07

## Project aim

Develop and evaluate a reproducible method in which AI systems help researchers compare scientific and mathematical theories at the level of concepts, assumptions, inferential structure, mathematical form, mechanisms, and empirical interpretation. The target output is not merely a similarity judgment: it is an auditable candidate relation, a precisely stated transfer condition, and—where justified—a new proposition that can be independently proved, computed, or tested.

## Main research question

Under what conditions can AI-assisted comparison of theories from different disciplines produce reliable, non-trivial, and independently verifiable scientific knowledge?

## Scope of the first study

The initial empirical scope is mathematics and physics. The method may later be extended to other disciplines, but the first paper will not claim universal coverage.

## Repository responsibilities and reuse

This repository maintains the research methodology, benchmark design and evaluations, and project-specific case studies. In particular, the variational-principle and path-space studies and their specialized comparison fields remain here.

The separate [Research AI Hub](https://github.com/lm846802297-bit/research-ai-hub) maintains reusable Research OS skills and general-purpose templates, including [theory cards](https://github.com/lm846802297-bit/research-ai-hub/blob/main/templates/theory-card.md), [comparison matrices](https://github.com/lm846802297-bit/research-ai-hub/blob/main/templates/comparison-matrix.md), [transfer certificates](https://github.com/lm846802297-bit/research-ai-hub/blob/main/templates/transfer-certificate.md), and [computation and validation provenance records](https://github.com/lm846802297-bit/research-ai-hub/blob/main/templates/computation-provenance.md). This project's existing methodology and case records remain part of its research history; case-specific additions need not be moved into a generic template.

The [Research AI Hub case-study index](https://github.com/lm846802297-bit/research-ai-hub/blob/main/case-studies/README.md) is the entry point for its Robin pilots. Reuse their records by linking to the owning repository rather than maintaining a second, independently edited case record. The underlying manuscripts, data, and results remain authoritative in their respective research repositories.

For a fixed experiment or citation, record the source repository, full commit ID, exact file path, and relevant source and input hashes. Record template, prompt, and model versions when they form part of the evidence. A moving-branch link alone is not a fixed citation. Reproducibility snapshots, if needed, must identify their source and be labeled as snapshots. See the [case index](cases/README.md) for the Robin source snapshot recorded when these links were added.

## Six core deliverables

1. `01_concepts/concept_table.md` — operational vocabulary and definitions.
2. `02_comparison/comparison_matrix.md` — theory representation and comparison protocol.
3. `03_relations/relation_taxonomy.md` — typed relation system and formal mapping template.
4. `04_originality/originality_report.md` — comparison with adjacent methods and provisional novelty boundary.
5. `05_questions/research_questions.md` — research questions and candidate propositions.
6. `06_validation/validation_protocol.md` — evidence, proof, computation, and reproducibility protocol.

## Acceptance criteria for v0.1

- All six deliverables exist and cross-reference one another.
- Similarity, analogy, structural correspondence, formal interpretation, and theorem transfer are distinguished.
- Every candidate relation has explicit assumptions, mapping, preserved structure, and failure conditions.
- Literature claims have traceable sources; preliminary judgments are labelled as such.
- No claim of empirical effectiveness or novelty is made before a benchmark and systematic prior-art review.

## Repository layout

```text
.
├── README.md
├── 01_concepts/
├── 02_comparison/
├── 03_relations/
├── 04_originality/
├── 05_questions/
├── 06_validation/
├── references/
├── cases/
├── data/
├── code/
├── provenance/
└── CHANGELOG.md
```

## Current status

The conceptual framework and six core deliverables are drafted. Two source-grounded case studies have been developed:

- **CASE-001 — Variational principles and Bayesian inference:** compares Hamilton's principle, variational Bayesian inference, the free-energy principle, Onsager–Machlup path MAP, and path-space variational inference. It includes exact identities, a nonlinear-drift hard-negative example, and an independently checked symbolic derivation.
- **CASE-002 — Path-space entropy and Euclidean path integrals:** derives the Girsanov path-KL identity, path-space Gibbs variational identity, and Feynman–Kac mapping; distinguishes Onsager–Machlup small-tube functionals from Girsanov likelihood ratios; and establishes the relative OM contrast / path-KL identity in the constant-drift Brownian case. A one-million-path Monte Carlo check validates the constant-drift result.

The second case establishes a rough-path OM/KL theorem for bounded C^3 drift fields and additive isotropic Brownian diffusion. It derives the exact smooth-center OM small-ball ratio, proves continuity of the Girsanov density in step-2 rough-path topology, obtains the explicit drifted OM action, and identifies the relative OM contrast with path-space KL. The earlier uniform-topology exactness criterion is retained as the explanation for why second-level area information is needed for non-gradient drifts.

These cases reconstruct established results and test the comparison protocol. They do not establish general AI performance superiority or claim a new general physical theorem. The next stage is to select a genuine transfer problem from an existing mathematical-physics research project and evaluate the method against appropriate baselines.

See `cases/CASE-001_variational_principles_and_bayesian_inference.md` and `cases/CASE-002_path-space-entropy/`.

## Contribution and review policy

Research changes should be made on topic branches and submitted through pull requests. `main` is the reviewed project record. Every substantive case study should retain primary-source references, exact definitions and assumptions, mapping records, counterexamples, and validation artifacts.

## Reproducibility and provenance

For computational claims, archive source commit identifiers, source and input hashes, software and hardware environments, numerical settings, native outputs, convergence/error analyses, and independent validation. For literature and conceptual claims, record source versions, access dates, precise locations, and the chain from source evidence to the claim. See `06_validation/validation_protocol.md` and `provenance/`.
