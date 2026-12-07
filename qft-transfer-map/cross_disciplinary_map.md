# QFT Methods Beyond Physics

**Version:** 1.0.0  
**Scope:** Applications of QFT-derived, statistical-field, and stochastic-response methods outside physics. The status labels refer to the maturity of the method in a specific model class.

## 1. Domain map

| Target discipline | Methods with strongest connection | Established use | Research frontier |
|---|---|---|---|
| Chemistry and molecular science | M01, M03, M04, M07, M10 | GW/BSE Green-function methods for electronic excitations; path-integral approaches to nuclear quantum effects | Embedded many-body methods, interfaces, non-adiabatic and open-system dynamics |
| Biology and ecology | M07, M08, M11, M12 | Reaction-diffusion, branching, birth-death, and population models | Memory, spatial disorder, multi-species coupling, boundary effects |
| Epidemiology | M08, M11, M12 | Stochastic infection/branching models and absorbing-state transitions | Network heterogeneity, non-Markovian transmission, intervention-dependent response |
| Neuroscience | M02, M03, M08, M11, M14 | Neural-field and statistical-physics models of population activity | Reliable identification of scaling regimes, heterogeneous connectivity, response and memory |
| Machine learning and AI | M02, M08, M09, M14 | Statistical mechanics of neural networks, mean-field limits, replica and random-matrix methods | Finite-width corrections, training dynamics, representation changes, diffusion/generative models |
| Complex networks | M08, M11, M12, M14 | Percolation, epidemic spreading, branching, and absorbing-state field theories | Temporal networks, correlated disorder, non-Markovian dynamics |
| Climate and earth-system science | M07, M08, M10, M11 | Stochastic fluid models, turbulence RG, coarse-grained hydrodynamics | Multiscale coupling, anisotropy, memory, rare events and extremes |
| Economics and social dynamics | M01, M07, M08, M11, M14 | Stochastic path formulations and statistical-mechanics models of interacting agents | Micro-founded action functionals, non-equilibrium response, networked heterogeneous agents |

## 2. Chemistry and molecular science

**Most direct bridge:** many-body Green functions.

The GW approximation and Bethe–Salpeter equation use one- and two-particle Green-function structures to predict charged and neutral electronic excitations. These methods are established in materials science and increasingly used in molecular and chemical settings.

**Mathematical transfer:** propagators, self-energy, screened interactions, Dyson equations, and two-particle response kernels.

**Candidate questions:**
- How should environmental embedding and nonlocal screening be matched across molecular interfaces?
- Can open-system Keldysh methods improve descriptions of driven molecular excitations?
- Which effective operators control low-energy charge transfer in disordered molecular aggregates?

**Status:** established method family. A new contribution must be a new approximation, theorem, benchmark, or predictive application.

**Sources:** R17–R19.

## 3. Biology and ecology

**Most direct bridge:** Doi–Peliti and MSRJD.

Discrete population changes are naturally described by a master equation. The Doi–Peliti construction maps this equation to a field theory; MSRJD describes continuum stochastic dynamics through response fields. Dynamic RG can then identify scaling and universality near critical points.

**Mathematical transfer:** creation/annihilation operators, coherent-state functional integrals, response fields, vertices, and RG flow.

**Candidate questions:**
- How do non-Markovian birth/death rates alter absorbing-state critical behavior?
- How do spatially quenched environmental variations change multi-species reaction-diffusion scaling?
- How do partially reactive interfaces and boundary reservoirs alter survival and extinction statistics?

**Status:** established for specified stochastic reaction-diffusion and population models; not a generic field theory of all biological processes.

**Sources:** R13–R16.

## 4. Epidemiology and spreading processes

**Most direct bridge:** branching-process field theory and directed-percolation methods.

Infection and recovery events can be encoded as stochastic transitions. For selected local Markovian models, the long-distance critical behavior is described by absorbing-state field theories.

**Mathematical transfer:** master-equation representation, Doi–Peliti action, response-field vertices, and RG.

**Candidate questions:**
- How do temporal correlations in contact networks modify epidemic threshold scaling?
- What changes when the infection kernel has long memory?
- Can a boundary or spatial interface support a distinct spreading mode?

**Status:** established in idealized stochastic models. Real epidemiological systems require model-specific heterogeneity, data, and intervention structure.

## 5. Neuroscience

**Most direct bridge:** stochastic neural-field theory and response functions.

Population activity can be represented by coarse-grained fields. Stochastic field theory provides correlation and response functions; RG can test whether a model has a controlled scale-invariant regime.

**Mathematical transfer:** effective action, response field, correlation functions, dynamic scaling, and finite-size analysis.

**Candidate questions:**
- Does heterogeneous connectivity generate distinct scaling regimes?
- How do delays and adaptation produce nonlocal temporal kernels?
- Can response functions distinguish critical dynamics from noncritical broad-spectrum activity?

**Status:** emerging. Brain criticality is an active theoretical and empirical debate; a scaling fit alone is not a validated critical point.

**Sources:** R24.

## 6. Machine learning and AI

**Most direct bridge:** statistical mechanics of learning.

Neural-network ensembles, random weights, optimization landscapes, and training dynamics can be studied using statistical-mechanics methods. Mean-field, replica, random-matrix, and RG approaches have established theoretical literatures.

**Mathematical transfer:** partition functions, order parameters, saddle points, replicas, spectral density, dynamical mean-field equations, and scale-dependent effective descriptions.

**Candidate questions:**
- Can a controlled field theory characterize finite-width corrections to a mean-field learning limit?
- Are there RG variables that organize changes in representation across network depth?
- Can the dynamics of diffusion/generative models be related to a tractable stochastic action with measurable response observables?

**Status:** established as statistical mechanics of learning; the transfer of a particular QFT construction to a modern model remains model-dependent. The area is crowded, so the first project should isolate a narrow mathematical gap.

**Sources:** R22–R23.

## 7. Complex networks

**Most direct bridge:** percolation and absorbing-state field theory.

Percolation, epidemic spreading, branching, and extinction transitions can often be represented by field theories. RG identifies upper critical dimensions and scaling exponents in suitable limits.

**Mathematical transfer:** order-parameter fields, response fields, diagrammatics, and universality.

**Candidate questions:**
- How do temporal edges and non-Markovian contact processes alter the field theory?
- What is the effect of correlated degree disorder on the RG fixed point?
- Can multi-layer networks generate coupled critical modes?

**Status:** established for several model classes; novel work should focus on a well-defined network ensemble and a quantity that can be independently simulated.

**Sources:** R13–R16.

## 8. Climate and earth-system science

**Most direct bridge:** stochastic hydrodynamics and turbulence RG.

Fluid and active-scalar equations with random forcing admit response-field formulations. RG has been used to study scaling, anisotropy, compressibility, and turbulent transport.

**Mathematical transfer:** MSRJD, dynamic RG, effective hydrodynamic fields, correlation functions, and rare-event actions.

**Candidate questions:**
- How do memory kernels and anisotropic forcing modify passive-scalar scaling?
- Can rare-event path actions characterize extreme transport events?
- How do interfaces and layered media affect stochastic hydrodynamic modes?

**Status:** established in selected turbulence and stochastic-fluid models; broad climate prediction requires additional physical closures and data validation.

**Sources:** R16.

## 9. Economics and social dynamics

**Most direct bridge:** stochastic path measures and interacting-agent field theories.

Some agent-based models can be expressed as stochastic jump processes or Langevin equations. MSRJD/Doi–Peliti techniques can then provide response and correlation functions.

**Mathematical transfer:** path-space probability, large-deviation action, response fields, and coarse-graining.

**Candidate questions:**
- Can a micro-founded agent model yield a controlled continuum action?
- How do network heterogeneity and memory change collective fluctuation spectra?
- Can response functions distinguish competing mechanisms of collective instability?

**Status:** exploratory. A physical analogy is not an economic explanation. The transition requires a specified agent model, empirically interpretable variables, and falsifiable predictions. Avoid claims of “quantum economics” unless an actual quantum system is being modeled.

## 10. External-domain priority

1. **Stochastic reaction-diffusion and ecology:** strongest equation-level bridge and direct simulation route.
2. **Complex networks and epidemics:** strong existing field-theory foundation; useful for testing temporal disorder and memory.
3. **Neuroscience:** attractive bridge to collective dynamics; requires careful empirical validation.
4. **Machine learning:** high impact and mature statistical-physics literature; highly competitive.
5. **Chemistry:** strongest established Green-function transfer; new work must add a specific method or predictive gain.
6. **Climate/turbulence:** strong physical mathematics; model-specific closure and data demands.
7. **Economics/social dynamics:** exploratory and should follow a concrete stochastic model.

## 11. Source register

The full bibliographic metadata is in the source register. Key anchors are the GW/BSE chemistry reviews (R17–R19), reaction-diffusion and percolation field theories (R13–R16), statistical mechanics of deep learning (R22–R23), and neural criticality review (R24).
