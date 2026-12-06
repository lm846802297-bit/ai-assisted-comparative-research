# 2. Comparison Matrix and Protocol

## Theory comparison matrix

| Dimension | Theory A | Theory B | Comparison question | Required artifact |
|---|---|---|---|---|
| Domain and aim | To be filled | To be filled | Are the theories addressing the same class of questions? | Scope notes with primary citations |
| Basic objects | To be filled | To be filled | What entities or mathematical objects are posited? | Object inventory |
| Definitions | To be filled | To be filled | Which terms are primitive or defined? | Definition table |
| Assumptions | To be filled | To be filled | Which axioms, idealizations, boundary conditions, and parameter restrictions apply? | Assumption ledger |
| Relations and operations | To be filled | To be filled | Which relations, transformations, and operations organize the objects? | Relational graph |
| Dynamics / inference | To be filled | To be filled | How do states evolve or conclusions follow? | Rule and transition list |
| Invariants / constraints | To be filled | To be filled | What remains fixed or must be satisfied? | Invariant list and proof references |
| Observables / predictions | To be filled | To be filled | What could distinguish the theory empirically? | Prediction table |
| Interpretation | To be filled | To be filled | How do formal objects connect to physical or empirical systems? | Interpretation map |
| Known results | To be filled | To be filled | Which theorems, propositions, or empirical findings are established? | Result inventory |
| Limitations of mapping | To be filled | To be filled | Where does the proposed correspondence fail? | Counterexample / mismatch list |

### Additional fields required for variational theories

| Dimension | Theory A | Theory B | Comparison question | Required artifact |
|---|---|---|---|---|
| Variational object | To be filled | To be filled | Is the varied object a path, field, density, measure, control, or parameter? | Declared variable and function/measure space |
| Objective type | To be filled | To be filled | Is the criterion stationarity, minimum, maximum, or a constrained saddle? | First-variation statement and optimization direction |
| Admissible domain | To be filled | To be filled | Which support, regularity, boundary conditions, and variations are allowed? | Admissible-set definition |
| Reference measure | To be filled | To be filled | Relative to which measure is a probability density or action-weighted measure defined? | Base measure and Radon–Nikodym representation |
| Objective semantics | To be filled | To be filled | Does the functional encode physical action, negative log probability, KL divergence, or a computational loss? | Semantic interpretation and derivation |

## Standard workflow

1. **Source-grounded extraction:** extract definitions, assumptions, equations, theorems, and interpretations from primary sources. Record exact page, section, equation, theorem, DOI/URL, and access date. AI summaries are discovery aids, not source evidence.
2. **Independent representations:** represent each theory separately before comparing them.
3. **Candidate alignment:** generate lexical/conceptual, relational/inferential, mathematical/formal, mechanistic/empirical, and (where relevant) variational-objective alignments. Record evidence for each.
4. **Contrastive analysis:** search for mismatches in domains, quantifiers, boundary conditions, causal direction, parameter regimes, topology, regularity assumptions, and interpretation rules.
5. **Type the relation:** use the taxonomy in `03_relations/relation_taxonomy.md`. Do not call a relation an isomorphism unless bijectivity and structure preservation are established.
6. **Formulate a transfer claim:** state what may transfer (definition, lemma, theorem, model, mechanism, method, or prediction) and list required hypotheses.
7. **Independent validation:** use proof, counterexample search, numerical test, separate implementation, or empirical test as appropriate.
8. **Novelty audit:** search for prior formulations; distinguish novelty of relation, application, and result.

## Comparison quality scorecard

| Criterion | Pass condition |
|---|---|
| Source fidelity | Every substantive premise is traceable to a primary source. |
| Definition alignment | Mapped terms have compatible definitions or an explicit translation. |
| Structural preservation | Every claimed preserved relation is stated and checked. |
| Assumption compatibility | Required hypotheses are mutually satisfiable and listed. |
| Inferential validity | Claimed consequences follow under the mapping. |
| Interpretive adequacy | Formal correspondence has a defensible domain interpretation where needed. |
| Novelty status | Prior art has been searched and the novelty claim is narrowly stated. |
| Reproducibility | Another researcher can reconstruct the comparison and validation. |

Use categorical ratings initially. Calibrate numerical weights on benchmark cases rather than selecting them arbitrarily.