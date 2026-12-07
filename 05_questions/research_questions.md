# 5. Research Questions and Candidate Propositions

## Main research question

Under what conditions can AI-assisted comparison of theories from different disciplines produce reliable, non-trivial, and independently verifiable scientific knowledge?

## Subquestions

- **RQ1 — Representation:** What theory representation preserves definitions, assumptions, relations, mathematical structures, and interpretations needed for rigorous cross-disciplinary comparison?
- **RQ2 — Relation typing:** Can an AI-assisted workflow distinguish surface similarity, analogy, homomorphism, embedding, isomorphism, interpretation, reduction, complementarity, and competition with useful accuracy?
- **RQ3 — Mismatch detection:** Does explicit contrastive analysis reduce invalid mappings caused by different assumptions, domains, boundary conditions, quantifiers, or interpretations?
- **RQ4 — Transfer:** Under what formal conditions can a result from one theory be transported to another?
- **RQ5 — Discovery:** Can structured comparison generate useful propositions not directly stated in the source literature?
- **RQ6 — Evaluation:** Which metrics best predict whether a proposed relation leads to a valid proof, computation, or empirical test?

## Additional question from CASE-001

- **RQ7 — Variational semantics:** Does explicitly recording the variational object, objective type, admissible domain, and reference measure reduce false equivalence claims between action principles, Bayesian objectives, and path-space inference?

## Candidate propositions (to be tested, not assumed)

- **P1:** A theory representation that separately records definitions, assumptions, relations, models, and interpretations will produce fewer category errors than a representation based mainly on text embeddings or topic labels.
- **P2:** Typed relation classification plus explicit mismatch detection will improve the precision of cross-domain transfer claims relative to unconstrained LLM comparison.
- **P3:** A validation stage requiring a proof obligation, counterexample search, or empirical discriminant will reduce unsupported discovery claims.
- **P4:** Retrieval diversity and structural validity should be evaluated separately; maximizing semantic distance alone will not reliably maximize useful discovery.
- **P5:** The most useful AI contribution may occur in candidate generation and mapping construction, while reliability gains may come from independent formal or empirical validation.
- **P6:** Requiring an explicit variational object, objective type, admissible domain, and reference measure will improve relation-typing accuracy on pairs of theories that share variational notation but differ in mathematical semantics.

## Candidate case-study families

1. **Mathematical dynamics:** compare dynamical systems across fields using conjugacy, semiconjugacy, invariants, and stability structures.
2. **Variational principles:** compare optimization, action principles, energy minimization, and statistical inference while checking constraints and objective functionals.
3. **Diffusion and transport:** compare diffusion equations, capture processes, heat flow, and transport models, with careful treatment of boundary/interface conditions and observables.

Select final cases after prior-art search and feasibility review. Textbook analogies are useful for pipeline debugging but weak evidence of novel discovery.

## Candidate discovery record

For every new idea, record ID/date; source and target theories; original question; candidate mapping; typed relation; proposed proposition; assumptions and failure conditions; nearest known results; validation plan; status; and decision rationale.