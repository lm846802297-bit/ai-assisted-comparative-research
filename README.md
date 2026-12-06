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

The conceptual framework and six core deliverables are drafted. CASE-001 has now been completed as a source-grounded calibration case covering Hamilton's principle, variational Bayesian inference, the FEP inference objective, Onsager–Machlup path MAP, and path-space variational inference. It includes an independently checked symbolic hard-negative example and a refinement of the comparison schema.

The case reconstructs known results and makes no new physical theorem or empirical-superiority claim. The next stage is to select a transfer problem from an existing mathematical-physics research project and evaluate the method against appropriate baselines.

See `cases/CASE-001_variational_principles_and_bayesian_inference.md`.

## Contribution and review policy

Research changes should be made on topic branches and submitted through pull requests. `main` is the reviewed project record. Every substantive case study should retain primary-source references, exact definitions and assumptions, mapping records, counterexamples, and validation artifacts.

## Reproducibility and provenance

For computational claims, archive source commit identifiers, source and input hashes, software and hardware environments, numerical settings, native outputs, convergence/error analyses, and independent validation. For literature and conceptual claims, record source versions, access dates, precise locations, and the chain from source evidence to the claim. See `06_validation/validation_protocol.md` and `provenance/`.
