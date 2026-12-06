# 1. Concept Table

**Version:** 0.1  
**Status:** Operational definitions proposed for the project; subject to revision after case-study testing.

| Term | Operational definition | Evidence required | Common confusion to avoid |
|---|---|---|---|
| Domain | A field or subfield with a recognizable body of objects, methods, and explanatory aims. | Disciplinary sources and scope statement. | A domain is not simply a vocabulary cluster. |
| Theory | A structured package of objects, definitions, assumptions, rules, models, and interpretive commitments. | Primary theoretical sources. | A paper or a model is not automatically a complete theory. |
| Concept correspondence | A proposed relation between concepts in two theories, supported by definitions and inferential roles. | Definitions plus use-contexts. | Shared words or embeddings alone do not establish correspondence. |
| Semantic similarity | Similarity of wording, context, or encoded meaning. | Corpus or model-based similarity measure. | Semantic similarity is a retrieval signal, not proof of structural relation. |
| Analogy | A partial correspondence between relational structures in distinct domains. | Explicit source-target mapping and relevant relations. | Analogy need not be identity or isomorphism. |
| Structural correspondence | A mapping between selected components and relations that preserves a specified set of structures. | Mapping table and preservation tests. | The preserved structure must be stated; "same structure" is incomplete. |
| Isomorphism | A bijective structure-preserving mapping, with an inverse that also preserves the relevant structure. | Formal definitions and proof. | Similarity, partial mapping, and embedding are weaker relations. |
| Embedding | An injective mapping preserving the selected structure, not necessarily onto. | Injectivity and preservation proof. | Embedding does not imply equivalence of the full theories. |
| Interpretation / translation | A mapping from the language or theory of a source system into a target system that preserves designated logical consequences. | Translation of symbols/formulas and a soundness argument. | A variable substitution is not automatically a theory interpretation. |
| Mechanism correspondence | A mapping between organized causal or dynamical roles in two systems. | Mechanistic entities, activities, organization, and causal evidence. | Shared input-output patterns alone may be insufficient. |
| Theorem transfer | Derivation of a target-domain result from a source theorem under a proved translation or representation theorem. | Explicit hypotheses and proof of transfer. | A suggestive analogy does not license theorem transfer. |
| Model transfer | Reuse or adaptation of a mathematical model in a target domain with validated semantics and parameters. | Model equations, interpretation map, calibration or validation. | Formal equation similarity does not establish empirical adequacy. |
| Candidate discovery | A new, testable relation or proposition proposed by comparison. | Explicit statement, rationale, and discriminating test. | Novel-sounding language is not evidence of novelty. |
| Independent verification | Evaluation not relying solely on the model output that generated the claim. | Proof assistant, independent derivation, separate implementation, data, or expert audit. | Re-prompting the same model is not independent verification. |
| Provenance | Traceable record of sources, versions, prompts, model settings, transformations, and validation artifacts. | Persistent identifiers, hashes, dated logs. | A bibliography alone does not provide computational provenance. |

## Additional concepts introduced by CASE-001

| Term | Operational definition | Evidence required | Common confusion to avoid |
|---|---|---|---|
| Variational object | The mathematical entity over which an objective is varied: a trajectory, field, density, probability measure, control, or parameter vector. | Explicit domain and variable declaration. | Two functionals do not define the same problem merely because both are minimized. |
| Objective type | The variational criterion: stationarity, local/global minimum, maximum, or constrained saddle condition. | First- or higher-variation conditions and optimization statement. | Hamiltonian stationarity is not automatically global minimization. |
| Admissible domain | The function space or measure family, support, regularity, boundary conditions, and allowed variations. | Explicit admissible set and boundary/endpoint conditions. | A formal equation without its admissible domain is incomplete. |
| Reference measure | The base measure with respect to which a probability density or path-space Radon–Nikodym derivative is defined. | Explicit measure and absolute-continuity statement. | A negative-log density is not defined independently of its reference measure. |
| Gibbs/action representation | A probability measure represented as \\(\\Pi(dx)=Z^{-1}e^{-S(x)}\\mu(dx)\\). | Specified \\(S\\), \\(\\mu\\), normalization, and integrability. | The action alone does not determine a probability measure. |

## Minimal representation of a theory

Represent a theory as

\[
\mathcal{T}=(\mathcal{L},\mathcal{O},\mathcal{A},\mathcal{R},\mathcal{V},\mathcal{D},\mathcal{M},\mathcal{P},\mathcal{I}),
\]

where \\(\\mathcal{L}\\) is language and definitions; \\(\\mathcal{O}\\) objects; \\(\\mathcal{A}\\) axioms and constraints; \\(\\mathcal{R}\\) relations, operations and inference rules; \\(\\mathcal{V}\\) variational object and objective type; \\(\\mathcal{D}\\) admissible domain and boundary conditions; \\(\\mathcal{M}\\) mathematical or computational models; \\(\\mathcal{P}\\) probability structure and reference measure, when relevant; and \\(\\mathcal{I}\\) interpretation linking formal objects to empirical referents.

This is a project schema, not a claim that every discipline has one canonical formalization. Fields that do not apply should be marked not applicable with a reason rather than silently omitted.

## Candidate mapping record

Every proposed relation specifies: source and target theories; source and target objects; variational object; objective type; admissible domain and boundary conditions; reference measure when probabilities are involved; mapping \(\Phi\) and its domain/codomain; preserved relations or operations; assumptions required; unmapped or unpreserved structures; and evidence status (conjectured, supported, formally proved, empirically supported, or refuted).