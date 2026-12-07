# CASE-002 — Relation Graph

```mermaid
graph TD
  R[Reference path measure R] --> G[Girsanov drift change]
  G --> K[Path-space KL]
  K --> C[Quadratic stochastic-control energy]
  R --> T[Exponential potential tilt]
  T --> PG[Path-space Gibbs measure]
  PG --> FV[Free-energy / KL variational identity]
  R --> FK[Wiener reference measure]
  FK --> EU[Euclidean Feynman-Kac semigroup]
  EU --> PG
  OM[Small-tube / small-ball probabilities] --> OF[Onsager-Machlup functional]
  G -. related derivation .-> OF
  K -. distinct object .-> OF
  RT[Real-time oscillatory path integral] -->|analytic continuation / separate construction| EU
```

## Reading the graph

- Solid arrows indicate a construction or exact relationship under the assumptions stated in `formal_results.md`.
- Dashed arrows indicate a conceptual or derivational relationship where the objects remain distinct.
- The path-space KL is a divergence between probability laws.
- The OM functional is a small-neighborhood asymptotic object.
- The Euclidean Feynman–Kac path measure is a normalized Gibbs tilt of a Wiener reference measure.
- Real-time path-integral amplitudes are not probability measures.
\n## Relative OM / path-KL bridge\n\nFor equivalent path measures with a sufficiently regular Radon–Nikodym density, the OM reweighting theorem identifies the relative OM contrast with the negative log density. In the constant-drift example this contrast depends only on endpoint displacement and extends continuously to all continuous paths. Its negative expectation under the changed path law equals the path-space KL divergence. See Section 8 of `formal_results.md`.\n

## Enhanced rough-path OM/KL bridge

```mermaid
graph TD
  W[Brownian motion] --> L[Stratonovich step-2 lift]
  L --> R[Reference rough-path measure]
  R --> OM[Exact smooth-center OM ratio]
  B[Bounded C3 drift] --> G[Girsanov log-density]
  L --> I[Continuous rough integral]
  B --> I
  I --> G
  G --> P[Drifted rough-path measure]
  OM --> S[OM measure reweighting]
  G --> S
  S --> D[Relative OM contrast = -log RN density]
  D --> K[Path-space KL identity]
```

The first-level uniform topology loses signed-area information. The step-2 lift retains it, making the Girsanov density continuous for non-gradient drift fields under the theorem assumptions. Carfagnini & Gordina's Heisenberg-group OM theorem is a close two-dimensional predecessor under a different horizontal semimetric.
