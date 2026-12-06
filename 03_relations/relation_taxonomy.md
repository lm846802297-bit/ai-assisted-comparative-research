# 3. Taxonomy of Relations Between Theories

## Typed relation catalogue

| Relation | Formal / operational criterion | What it licenses | What it does not license by itself |
|---|---|---|---|
| Terminological overlap | Shared labels or vocabulary. | Search expansion and disambiguation. | Concept identity or structural relation. |
| Conceptual correspondence | Concepts play similar definitional or inferential roles. | Focused comparison. | Mathematical equivalence. |
| Analogy | Partial relational mapping between domains. | Hypothesis generation and model inspiration. | Direct theorem transfer. |
| Shared variational syntax | Both formulations extremize functionals, but their varied objects, domains, objective semantics, or admissible variations differ. | A weak structural analogy and a focused comparison. | Objective identity, physical equivalence, or theorem transfer. |
| Objective identity | Two objectives are equal up to an explicitly stated additive constant and positive scale on the same admissible set. | Equivalence of the corresponding argmin/argmax problems under the stated sign and scale. | Equivalence of the theories or their empirical interpretations. |
| Probabilistic action representation | A measure has a Gibbs/Radon–Nikodym form \(\Pi(dx)=Z^{-1}e^{-S(x)}\mu(dx)\) relative to a specified reference measure. | A precise bridge between action-like functionals and probability measures. | A unique probability measure from \(S\) alone, without \(\mu\) and normalization. |
| Homomorphism | Mapping preserves selected operations or relations. | Transfer of properties preserved by that homomorphism, subject to proof. | Invertibility or full equivalence. |
| Embedding | Injective structure-preserving map. | Representation of one structure inside another. | Surjectivity or equivalence of theories. |
| Isomorphism | Bijective structure-preserving map with structure-preserving inverse. | Equivalence of specified mathematical structures. | Identity of empirical interpretation or research aims. |
| Definitional equivalence | Each theory can define the other's primitives and translations are mutually conservative in the relevant sense. | Strong formal equivalence of formulations. | Same empirical content without interpretation evidence. |
| Interpretability | One theory admits a suitable interpretation in another. | Certain consistency or relative-strength results under precise metatheoretic conditions. | Equiconsistency or equivalence automatically. |
| Generalization / specialization | One theory is obtained as a broader or restricted case under explicit conditions. | Conditional transfer between general and special cases. | Validity outside restriction conditions. |
| Reduction | Relevant results of one theory are derivable or recoverable from a base theory plus bridge principles or limits. | A specified explanatory or derivational reduction. | Elimination of all higher-level concepts. |
| Complementarity | Theories address distinct but jointly relevant aspects or scales. | Joint use and integrated explanation. | Logical compatibility without checking. |
| Competition | Theories make incompatible claims or predictions over a shared domain. | Discriminating tests and comparative evaluation. | A verdict without evidence. |
| Mechanistic correspondence | Organized causal roles or processes align across domains. | Mechanism-based hypothesis generation. | Formal isomorphism unless mathematically shown. |
| Non-correspondence / false friend | Apparent similarity fails under definitions, assumptions, or inference. | Conceptual clarification and prevention of invalid transfer. | A general claim that theories are unrelated in every respect. |

## Relation graph

```mermaid
graph TD
  A[Theory A] --> C[Candidate mapping]
  B[Theory B] --> C
  C --> D{What is preserved?}
  D --> E[Conceptual / shared variational syntax]
  D --> F[Objective identity]
  D --> G[Homomorphism / embedding]
  D --> H[Isomorphism]
  D --> I[Interpretation / reduction]
  D --> J[Probabilistic action representation]
  D --> K[Competition / complementarity]
  E --> L[Generate candidate hypothesis]
  F --> M[Transfer objective-level result]
  G --> N[Conditional property transfer]
  H --> O[Transfer structure-dependent results]
  I --> P[Derive target-theory consequence]
  J --> Q[Construct path measure]
  K --> R[Design discriminating test]
  L --> S[Independent validation]
  M --> S
  N --> S
  O --> S
  P --> S
  Q --> S
  R --> S
  O --> P[Validated / revised / rejected claim]
```

## Formal example: structure-preserving dynamics

Let two models have state spaces \(X_A\), \(X_B\), evolution maps \(F_A\), \(F_B\), and a proposed map \(\Phi:X_A\to X_B\). A candidate dynamical correspondence may require

\[
\Phi\circ F_A=F_B\circ\Phi.
\]

This commuting condition says mapping after evolution agrees with evolving after mapping. Additional assumptions are required for stronger claims, including invertibility, regularity, domain compatibility, and preservation of observables or measures.

For invariants one may require

\[
I_B(\Phi(x))=I_A(x)
\]

on the stated domain. These equations are a schema for constructing and testing a mapping, not evidence that a particular pair of theories satisfies it.

## Required relation statement

> We propose that [source structure] is related to [target structure] by [mapping]. The mapping preserves [explicit structures] under assumptions [list]. It does not preserve [known differences]. Therefore, it licenses [specific transfer] and motivates [candidate proposition]. The claim is supported by [proof/data/source] and has status [conjectured / proved / empirically supported / refuted].